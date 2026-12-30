for f in "$@"; do convert $f -bordercolor '#f4f4f4' -border 4 -fuzz 3% -trim +repage -resize 672x672 -gravity center -background '#f4f4f4' -extent 768x768 $f; done
