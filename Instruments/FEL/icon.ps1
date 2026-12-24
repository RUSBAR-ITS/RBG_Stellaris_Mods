# Package the approved Artificial Star artwork from the permanent source paintings.
using namespace System.Drawing
using namespace System.Drawing.Drawing2D
using namespace System.Drawing.Imaging

$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
$root = (Resolve-Path -LiteralPath "$PSScriptRoot\..\..").Path
$sources = "$root\docs\FEL\artwork"
$mod = "$root\FEL\mod"
$work = [IO.Directory]::CreateDirectory("$root\TMP\FEL").FullName
$dest = [IO.Directory]::CreateDirectory("$mod\gfx\interface\icons\ascension_perks").FullName

function Draw-FelArtwork([Bitmap]$Canvas, [string]$Name, [Rectangle]$Crop, [GraphicsPath]$Mask) {
    $source = [Bitmap]::new("$sources\$Name")
    $g = [Graphics]::FromImage($Canvas)
    $attrs = [ImageAttributes]::new()
    try {
        $g.InterpolationMode = 'HighQualityBicubic'
        $g.PixelOffsetMode = 'Half'
        $attrs.SetWrapMode('TileFlipXY')
        if ($Mask) { $g.SetClip($Mask) }
        if ($Crop.IsEmpty) {
            $Crop = [Rectangle]::new(0,0,$source.Width,$source.Height)
        }
        $target = [Rectangle]::new(0,0,$Canvas.Width,$Canvas.Height)
        $g.DrawImage($source,$target,$Crop.X,$Crop.Y,$Crop.Width,$Crop.Height,[GraphicsUnit]::Pixel,$attrs)
    } finally {
        $attrs.Dispose()
        $g.Dispose()
        $source.Dispose()
    }
}

$cover = [Bitmap]::new(512,512,[PixelFormat]::Format24bppRgb)
try {
    Draw-FelArtwork $cover 'fel_cover.png' ([Rectangle]::Empty) $null
    $cover.Save("$mod\thumbnail.png",[ImageFormat]::Png)
} finally {
    $cover.Dispose()
}

# The approved crop keeps the fingertips inside the hexagon. Mirror the sky at the tips.
$art = [Bitmap]::new(520,600)
$clip = [GraphicsPath]::new()
$clip.AddPolygon([Point[]]@(
    [Point]::new(0,155), [Point]::new(250,0), [Point]::new(270,0), [Point]::new(520,155),
    [Point]::new(520,445), [Point]::new(270,600), [Point]::new(250,600), [Point]::new(0,445)
))
$icon = [Bitmap]::new(52,60)
try {
    Draw-FelArtwork $art 'fel_artificial_star.png' ([Rectangle]::new(40,-24,1174,1355)) $clip
    $art.Save("$work\fel_icon_art.png",[ImageFormat]::Png)

    # Downsample the masked painting for antialiased edges at native size.
    $g = [Graphics]::FromImage($icon)
    try {
        $g.InterpolationMode = 'HighQualityBicubic'
        $g.PixelOffsetMode = 'Half'
        $g.DrawImage($art,0,0,52,60)
    } finally {
        $g.Dispose()
    }
    $icon.Save("$work\fel_icon.png",[ImageFormat]::Png)

    # Store one uncompressed BGRA8 surface with straight alpha.
    $file = [IO.BinaryWriter]::new([IO.File]::Create("$dest\fel_ap_heirs_of_the_ancients.dds"))
    try {
        $header = @(0x20534444,124,0x100F,60,52,208,0,0) + (@(0) * 11) +
                  @(32,0x41,0,32,0xFF0000,0xFF00,0xFF,0xFF000000,0x1000,0,0,0,0)
        foreach ($word in $header) { $file.Write([int]$word) }
        for ($y=0; $y -lt 60; $y++) {
            for ($x=0; $x -lt 52; $x++) { $file.Write($icon.GetPixel($x,$y).ToArgb()) }
        }
    } finally {
        $file.Dispose()
    }
} finally {
    $icon.Dispose()
    $art.Dispose()
    $clip.Dispose()
}
