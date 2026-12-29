# Rebuild the six permanent REF artwork inputs. Normal editor builds read the DDS files directly.
using namespace System.Drawing
using namespace System.Drawing.Drawing2D

$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
$source = Join-Path $PSScriptRoot '../../../docs/RBG_SSM_4K/artwork/rbg_ssm_4k_reserve.png'
$output = Join-Path $PSScriptRoot 'templates/reserve'
$size = 45
$scale = 4

function Add-ReserveMark([Graphics]$Canvas, [GraphicsPath]$Shape, $Top, $Bottom, [single]$Border = 3.6) {
    $bounds = $Shape.GetBounds()
    $brush = [LinearGradientBrush]::new($bounds, [ColorTranslator]::FromHtml($Top),
        [ColorTranslator]::FromHtml($Bottom), [LinearGradientMode]::Vertical)
    $pen = [Pen]::new([Color]::FromArgb(255, 4, 12, 18), $Border)
    $pen.LineJoin = [LineJoin]::Round
    try {
        $Canvas.DrawPath($pen, $Shape)
        $Canvas.FillPath($brush, $Shape)
    } finally {
        $brush.Dispose()
        $pen.Dispose()
        $Shape.Reset()
    }
}

function Add-ReserveSymbols([Graphics]$Canvas, $Kind, $Operation) {
    $shape = [GraphicsPath]::new()
    try {
        switch ($Kind) {
            'produces' {
                # Worker bust and hard hat.
                $shape.AddBezier(2, 42, 2, 31, 21, 31, 21, 42)
                $shape.CloseFigure()
                Add-ReserveMark $Canvas $shape '#9ce6ff' '#2187bc'
                $shape.AddEllipse(6, 24, 11, 11)
                Add-ReserveMark $Canvas $shape '#e5fbff' '#58bce5' 3
                $shape.AddArc(5, 22, 13, 12, 180, 180)
                $shape.AddLines([Point[]]@('20,28','20,30','3,30','3,28'))
                $shape.CloseFigure()
                Add-ReserveMark $Canvas $shape '#e5fbff' '#42bde8' 2
            }
            'upkeep' {
                # Open wrench with a pierced handle.
                $shape.AddPolygon([Point[]]@('10,31','10,26','14,22','18,22','14,27','17,30',
                    '22,26','22,30','18,34','13,34','6,42','3,42','2,39'))
                Add-ReserveMark $Canvas $shape '#ffffff' '#87a6c5'
                $Canvas.FillEllipse([Brushes]::Black, 4, 38, 2, 2)
            }
            'cost' {
                # Three coins in perspective.
                foreach ($y in 36, 31, 26) {
                    $shape.AddLine(3, $y, 3, ($y + 3))
                    $shape.AddBezier(3, ($y + 3), 4, ($y + 7), 19, ($y + 7), 20, ($y + 3))
                    $shape.AddLine(20, ($y + 3), 20, $y)
                    $shape.CloseFigure()
                    Add-ReserveMark $Canvas $shape '#fff49b' '#c06809' 3
                }
                $shape.AddEllipse(3, 23, 17, 6)
                Add-ReserveMark $Canvas $shape '#fffcc8' '#ffb826' 2
            }
        }
        if ($Operation -eq 'add') {
            $shape.AddPolygon([Point[]]@('32,25','37,25','37,31','43,31','43,36','37,36',
                '37,42','32,42','32,36','26,36','26,31','32,31'))
            Add-ReserveMark $Canvas $shape '#fff79d' '#ffab15'
        } else {
            $shape.AddPolygon([Point[]]@('23,38','30,31','34,35','38,30','35,27','43,26',
                '43,35','41,33','34,41','30,37','26,41'))
            Add-ReserveMark $Canvas $shape '#bcffa1' '#16df4c'
        }
    } finally {
        $shape.Dispose()
    }
}

function Export-ReserveModifier([Image]$Lock, $Kind, $Operation) {
    $side = $scale * $size
    $art = [Bitmap]::new($side, $side)
    $canvas = [Graphics]::FromImage($art)
    $bitmap = [Bitmap]::new($size, $size)
    $target = [Graphics]::FromImage($bitmap)
    try {
        $canvas.ScaleTransform($scale, $scale)
        $canvas.SmoothingMode = [SmoothingMode]::AntiAlias
        $canvas.InterpolationMode = [InterpolationMode]::HighQualityBicubic
        $canvas.DrawImage($Lock, 5, 0, 35, 35)
        Add-ReserveSymbols $canvas $Kind $Operation
        $target.InterpolationMode = [InterpolationMode]::HighQualityBicubic
        $target.PixelOffsetMode = [PixelOffsetMode]::HighQuality
        $target.DrawImage($art, 0, 0, $size, $size)

        # Match the existing uncompressed BGRA8 reserve format. Replace every pixel.
        $data = [IO.File]::ReadAllBytes((Join-Path $PSScriptRoot '../templates/reserve/modifier.dds'))
        if ($data.Length -ne (128 + 4 * $size * $size)) { throw 'Unexpected reserve DDS size' }
        $i = 128
        for ($y = 0; $y -lt $size; $y++) {
            for ($x = 0; $x -lt $size; $x++) {
                $pixel = $bitmap.GetPixel($x, $y)
                $data[$i] = $pixel.B
                $data[$i+1] = $pixel.G
                $data[$i+2] = $pixel.R
                $data[$i+3] = $pixel.A
                $i += 4
            }
        }
        [IO.File]::WriteAllBytes((Join-Path $output "${Kind}_$Operation.dds"), $data)
    } finally {
        $target.Dispose()
        $bitmap.Dispose()
        $canvas.Dispose()
        $art.Dispose()
    }
}

[void][IO.Directory]::CreateDirectory($output)
$lock = [Image]::FromFile($source)
try {
    foreach ($kind in 'produces', 'upkeep', 'cost') {
        foreach ($operation in 'add', 'mult') {
            Export-ReserveModifier $lock $kind $operation
        }
    }
} finally {
    $lock.Dispose()
}
