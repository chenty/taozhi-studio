using namespace System.Drawing
Add-Type -AssemblyName System.Drawing
Set-Location $PSScriptRoot
$dark='111D32';$lime='D1FF55';$blue='ABC8FF';$paper='F6F5EC';$grey='53647B'
function brush($c){[SolidBrush]::new([ColorTranslator]::FromHtml("#$c"))}
function box($x,$y,$w,$h,$c){$g.FillRectangle((brush $c),$x,$y,$w,$h)}
function t($s,$x,$y,$size,$c=$ink,$weight=1,$family='Microsoft YaHei'){
 $font=[Font]::new($family,$size,[FontStyle]$weight,[GraphicsUnit]::Pixel)
 $fmt=[StringFormat]::GenericTypographic
 $width=$g.MeasureString($s,$font,3000,$fmt).Width
 if($x+$width -gt 1040){Write-Output "overflow $i $s $width"}
 $g.DrawString($s,$font,(brush $c),[PointF]::new($x,$y),$fmt)
 $font.Dispose()
}
function num($s,$x,$y,$size,$c=$ink){t $s $x $y $size $c 1 'Arial'}
$sheet=[Bitmap]::new(972,1296);$sg=[Graphics]::FromImage($sheet)
$sg.InterpolationMode='HighQualityBicubic'

$ink='221E1B';$red='B52612';$bg='FBF6EC'
$art=[Image]::FromFile("$pwd/ink.png")
function penword($s,$x,$y,$z,$c=$ink){t $s $x $y $z $c 1 '华文行楷'}
function panel($n,$label,$title,$a,$d,$e,$end){
 $script:i=$n;$script:b=[Bitmap]::new(1080,1440);$script:g=[Graphics]::FromImage($b)
 $g.TextRenderingHint='AntiAliasGridFit';$g.InterpolationMode='HighQualityBicubic'
 box 0 0 1080 1440 $bg
 box 58 46 163 54 $red
 t '绘 东 方' 78 51 33 $bg
 t $label 253 49 33
 num "0$n   /   09" 875 54 32 $red
 $y=258
 if($n -eq 1){
 penword '十吨重的巨兽' 64 133 124
 penword '落地像只猫？' 98 274 142 $red
 $y=454
 }else{penword $title 52 128 ([math]::Min(102,[math]::Floor(958/$title.Length)))}
 $g.DrawImage($art,[Rectangle]::new(55,$y,970,637),[Rectangle]::new((512*(($n-1)%3)+9),(341*[math]::Floor(($n-1)/3)+9),494,324),[GraphicsUnit]::Pixel)
 if($n -eq 1){
 t 'AI 视频里的重量感，藏在爪子底下。' 65 1139 52
 box 65 1250 951 3 $ink
 t '拆解 3 条特效教程   /   第 7 张附完整提示词' 68 1291 40 $red
 }else{
 t $a 64 936 50 $red
 t $d 65 1031 42 $ink 0
 t $e 65 1101 42 $ink 0
 box 63 1220 950 3 $ink
 penword $end 62 1264 ([math]::Min(57,[math]::Floor(950/$end.Length)))
 }
 $b.Save("$pwd/0$n.png",[Imaging.ImageFormat]::Png)
 $sg.DrawImage($b,[Rectangle]::new((324*(($n-1)%3)),(432*[math]::Floor(($n-1)/3)),324,432))
 $g.Dispose();$b.Dispose()
}
panel 1 'AI 视频  /  导演手记'
panel 2 '开场  /  先让人看出破绽' '这座桥，胆子真大' '十吨压上来，连粒灰都没动。' '把狮子遮住，只看桥面。你能猜出来，' '刚才落下的是一头巨兽，还是一只猫？' '想让狮子显得重，先给桥加戏。'
panel 3 '原片  /  冲击力设计' '为什么连放七个反例？' '前 10 秒，先让人看见「轻」。' '第 10 至 16 镜，骑兵接连冲撞，却显得轻飘。' '到第 9.7 秒，画面一转，巨爪压上石桥。' '带着上一镜的「轻」，去看这一掌的重。'
panel 4 '改写  /  接触点' '别急着让整座桥炸开' '先写清楚，哪一块石板先裂。' '试写「巨兽震撼落地，石桥轰然崩塌。」' '改写「前爪压住青石，裂纹从趾尖向外爬。」' '观众顺着裂纹，就能找到力从哪儿来。'
panel 5 '改写  /  时间顺序' '灰尘也会抢戏' '爪子还没碰到桥，烟先糊了满屏。' '试着把动作分三拍。爪子落稳，碎石弹起，' '最后，薄薄一层灰沿桥面向两边推开。' '把画面停在触地那一刻，能看清爪尖吗？'
panel 6 '改写  /  远处的反应' '这一掌，拍到了谁？' '看桥那头，红衣人的袖子动了。' '先让尘浪越过桥面。等它抵达旅人脚边，' '衣袖才向后翻起，旅人抬手挡灰。' '隔着半座桥，也能看出这一掌有多重。'
panel 7 '收藏  /  原创视频提示词' '这一段，直接拿去试' '固定低机位，白狮跃上山间石桥。' '前爪压住青石，停一瞬。裂纹从趾尖蔓延，' '碎石弹起，尘浪贴地推向桥头的红衣旅人。' '尘浪抵达，旅人衣袖翻起，抬手遮脸。'
panel 8 '换场景  /  检查是否学会' '桥换成水，还能照抄吗？' '保留先后顺序，换掉材料的反应。' '石桥上，爪下先开裂，碎石再跳起来。' '浅水里，爪边先溅水，涟漪再推歪远处倒影。' '要让这头巨兽显得温柔，你会怎么拍？'
panel 9 '收尾  /  让读者试一次' '十吨重，也能轻轻碰' '把镜头从爪子移到鼻尖。' '白狮低头，在离手心一寸的地方停住。' '旅人伸手碰它。鼻息只吹动了袖口的一根线。' '一座桥能写重，一根线也能写轻。'
$sheet.Save("$pwd/preview.png",[Imaging.ImageFormat]::Png)

