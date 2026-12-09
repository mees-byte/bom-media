# cut4: like cut3 + FULL VIDEO tag again mid-video (M..M+6s) + end card with long-video thumbnail on the outro
O=$1; A1=$2; B1=$3; A2=$4; B2=$5; M=$6
D1=$(python3 -c "print(round($B1-$A1,3))"); D2=$(python3 -c "print(round($B2-$A2,3))"); E=$(python3 -c "print(round($B1-$A1+$B2-$A2+0.8,3))")
ffmpeg -v error -y -ss $A1 -t $D1 -i VIDEO.mp4 -ss $A2 -t $D2 -i VIDEO.mp4 -ss 788.21 -i VIDEO.mp4 -i fullvideo_tag.png -i endcard_link.png \
 -filter_complex "[0:v]fps=30,setsar=1,format=yuv420p[v1];[1:v]fps=30,setsar=1,format=yuv420p[v2];[2:v]fps=30,setsar=1,format=yuv420p[v3];[0:a]aresample=48000,afade=t=in:d=0.2,afade=t=out:st=$(python3 -c "print(round($D1-0.25,2))"):d=0.25[a1];[1:a]aresample=48000,afade=t=in:d=0.25,afade=t=out:st=$(python3 -c "print(round($D2-0.4,2))"):d=0.4[a2];[2:a]aresample=48000[a3];[v1][a1][v2][a2][v3][a3]concat=n=3:v=1:a=1[vc][a];[vc][3:v]overlay=0:0:enable='between(t,0,7)+between(t,$M,$M+6)'[vt];[vt][4:v]overlay=0:0:enable='gte(t,$E)'[v]" \
 -map "[v]" -map "[a]" -c:v libx264 -preset veryfast -crf 21 -c:a aac -b:a 160k -movflags +faststart $O
