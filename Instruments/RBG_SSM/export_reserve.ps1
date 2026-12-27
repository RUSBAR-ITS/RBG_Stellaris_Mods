# Export the approved source art to the four permanent generator inputs.
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
$source = Join-Path $PSScriptRoot '../../docs/RBG_SSM_4K/artwork/rbg_ssm_4k_reserve.png'
$output = Join-Path $PSScriptRoot 'templates/reserve'
[void][IO.Directory]::CreateDirectory($output)

function Export-SsmReserveTexture([Drawing.Image]$Icon, [int]$Size, [string]$Variant) {
    $bitmap = [Drawing.Bitmap]::new($Size, $Size)
    $graphics = [Drawing.Graphics]::FromImage($bitmap)
    try {
        $graphics.InterpolationMode = [Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
        $graphics.PixelOffsetMode = [Drawing.Drawing2D.PixelOffsetMode]::HighQuality
        $graphics.DrawImage($Icon, 0, 0, $Size, $Size)

        # Uncompressed BGRA8 with straight alpha and one mip, as in Proper 4K UI.
        $header = [int[]]::new(32)
        $header[0] = 0x20534444
        $header[1] = 124
        $header[2] = 0x2100f
        $header[3] = $header[4] = $Size
        $header[5] = 4 * $Size
        $header[6] = $header[7] = 1
        $header[19] = 32
        $header[20] = 0x41
        $header[22] = 32
        $header[23] = 0xff0000
        $header[24] = 0xff00
        $header[25] = 0xff
        $header[26] = 0xff000000
        $header[27] = 0x1000
        $data = [byte[]]::new(128 + 4 * $Size * $Size)
        [Buffer]::BlockCopy($header, 0, $data, 0, 128)
        $index = 128
        for ($y = 0; $y -lt $Size; $y++) {
            for ($x = 0; $x -lt $Size; $x++) {
                $c = $bitmap.GetPixel($x, $y)
                if ($Variant -eq 'grey') {
                    $luma = [byte][Math]::Round(0.2126*$c.R + 0.7152*$c.G + 0.0722*$c.B)
                    $data[$index] = $data[$index+1] = $data[$index+2] = $luma
                } else {
                    $data[$index] = $c.B
                    $data[$index+1] = $c.G
                    $data[$index+2] = $c.R
                }
                $data[$index+3] = $c.A
                $index += 4
            }
        }
        [IO.File]::WriteAllBytes((Join-Path $output "$Variant.dds"), $data)
    } finally {
        $graphics.Dispose()
        $bitmap.Dispose()
    }
}

$image = [Drawing.Image]::FromFile($source)
try {
    Export-SsmReserveTexture $image 34 'color'
    Export-SsmReserveTexture $image 34 'grey'
    Export-SsmReserveTexture $image 58 'large'
    Export-SsmReserveTexture $image 45 'modifier'
} finally {
    $image.Dispose()
}
