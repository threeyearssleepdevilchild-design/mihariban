# 検品する人への案内
作品: 友達同士（ふだん5〜6人、最大8人）で通話しながら遊ぶブラウザ協力ホラー『ミハリバン』。アルキ=館内を歩いて謎を解く。ミハリ=カメラで見張り、照明・シャッター・電話で助ける。観戦=神視点。15分以内に脱出。人狼モード=アルキの1〜2人が人狼。
- 本体: /home/claude/mihariban/dev/index.html（1ファイル、行が長い。grep -o で切り出して読む）。マップ: maps/<id>.js、運ぶ謎: maps/q_alt.js、元の謎: maps/q_<id>.js。紹介: intro.html
- マップid: kominkan ryokan hospital school aqua depart(広) ship(広・新) yuen(広・新)
- 画面の見方: /tmp/d/shot.py の page()/launch()/start()/sheet() を使う。例は /tmp/h/cams.py、/tmp/h/room.py、/tmp/h/qlook.py。window.proto に内部がほぼ全部ある（proto.TUNE=調整値, proto.W=共有状態, proto.pl=自分, proto.mo=怪異, proto.setView('walk'|'cam'|'god'), proto.step(n), proto.render()）。URLの ?m=map&qz=謎番号&o=0。スマホは page(b,390,844,has_touch=True,is_mobile=True)、横は844x390
- 通信（複数人）: /tmp/h/wolf2.py が例。DBは (cd /tmp/t/fb && exec timeout 500 node rtdb.js) & で立てる。同じ番地を使うので、他の人とぶつかったら待つ。担当③だけが使う
- 決まり: リポジトリは絶対に変更しない。自分の道具は /tmp/rv<担当番号>/ に作る。CPUは2つだけなので、ブラウザは1度に1つ、解像度は小さめ、timeout を必ず付け、出力はファイルに書いて grep する（画像切れなどで大きな出力になる）。インターネット公開・push・他人への連絡はしない。所要は40分以内、道具の呼び出しは60回以内を目安に終える
- すでに決まっていること（蒸し返さない）: アカウント不要・無料、紹介ページに怪異は出さない、味方の人形の怪異に捕まっても脱落に数えない、人狼は脱落したら負け、最初の脱出から60秒で閉まり残った人は処刑、投票、人狼モードは運ぶ謎だけ、物を隠す妨害は弱めてある
