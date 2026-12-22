# -*- coding: utf-8 -*-
"""Generate Hanayori. service detail pages into haruka-portfolio/hanayori/service/"""
import os, html, urllib.parse
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "service")
os.makedirs(OUT, exist_ok=True)

S = [
 dict(slug="japanese", no="01", label="LESSON", en="JAPANESE COACHING", title="日本語レッスン・コーチング",
  lead="オンラインのマンツーマンレッスン。旅行・日常会話から、JLPT、就職面接、ホテル接客の敬語まで、目的に合わせて組み立てます。",
  who=["日本旅行の前に、すぐ使える日本語を身につけたい方","JLPTや日本での就職・面接に向けて準備したい方","ホテルや接客など、仕事で使う敬語を練習したい方","ひらがなを読めない入門の方から上級の方まで"],
  what=[("目的別のオーダーメイドレッスン","最初に目標と今のレベルをうかがい、旅行・試験・仕事など、その方のゴールに合わせて毎回の内容を組み立てます。"),
        ("専用教材つき","ローマ字・ふりがな・英語/韓国語の切り替えなど、読める文字や母語に合わせた教材をレッスンごとに用意します。"),
        ("話す時間を大切に","フリートークやロールプレイで、覚えた表現を実際に口に出して使う時間をたっぷりとります。"),
        ("英語・韓国語でサポート","説明は英語や韓国語でもできるので、入門の方でも安心して学べます。")],
  works=["生徒さん専用オーダーメイド教材","体験レッスン用スライド","文法解説資料「に vs で」"],
  book="https://pensight.com/x/haruka_nihongo"),
 dict(slug="corporate", no="", label="LESSON", en="CORPORATE JAPANESE", title="企業向け日本語グループレッスン",
  lead="外国人スタッフを迎える企業さま向けの、グループでの日本語レッスンです。職場の日常会話から接客・電話対応・報連相まで、業種とチームのレベルに合わせて、現場で必要な日本語を組み立てます。",
  who=["外国人スタッフを採用・受け入れている企業さま","スタッフどうしの日本語力の差に悩んでいるご担当者さま","接客や電話対応など、業務で使う日本語を身につけてほしい方","研修の一環として、継続的なレッスンを取り入れたい企業さま"],
  what=[("業種・現場に合わせたカリキュラム","ホテル・飲食・小売・オフィスなど、実際の職場で使う場面とことばから内容をつくります。"),
        ("レベル差のあるグループにも","入門の方と話せる方がまざったチームでも、全員が参加できるように進め方を工夫します。"),
        ("業務場面のロールプレイ","接客、電話対応、報連相など、明日から使えるやりとりを実際に練習します。"),
        ("ご担当者さまと共有","レッスンの内容やスタッフの様子を共有し、次のレッスンや研修計画に活かします。")],
  works=["生徒さん専用オーダーメイド教材","体験レッスン用スライド"]),
 dict(slug="english-korean", no="02", label="LESSON", en="ENGLISH & KOREAN", title="英語・韓国語レッスン（日本人向け）",
  lead="日本語を話す方に向けた英語・韓国語のレッスンです。日常会話レベルを目指す方から、旅行・仕事・推し活など目的のある方まで、一人ひとりのニーズに合わせて内容を組み立てます。",
  who=["英語や韓国語で、日常会話ができるようになりたい方","海外旅行で使えるフレーズを身につけたい方","仕事で外国の方とやりとりする機会がある方","好きなアーティストやドラマのことばを理解したい方"],
  what=[("日本語でていねいに説明","文法や発音のポイントは日本語で説明するので、初めての方でも安心です。"),
        ("ニーズに合わせて内容を設計","旅行・仕事・趣味など、使いたい場面から逆算してレッスンをつくります。"),
        ("会話の練習を中心に","よく使う表現を覚えて、すぐに話してみる。実際に使える力を育てます。"),
        ("自分専用の教材","日本語教師として教材をつくってきた経験を活かし、復習しやすい教材を用意します。")],
  works=["生徒さん専用オーダーメイド教材"]),
 dict(slug="materials", no="03", label="MATERIAL", en="LEARNING MATERIALS", title="オーダーメイド教材制作",
  lead="学習者に合わせた教材をつくります。ローマ字・ふりがな・翻訳の切り替え、フラッシュカード、クイズ、ロールプレイなど、使いたくなる仕掛けのある教材が得意です。",
  who=["生徒さん一人ひとりに合わせた教材を用意したい先生","オンラインレッスンで画面共有できる教材がほしい方","単語帳やクイズなど、楽しく復習できる仕組みがほしい方","スクールや講座の教材をまとめて整えたい方"],
  what=[("表示の切り替え","ローマ字・ふりがな・英語/韓国語訳などを、ボタンひとつで切り替えられる教材をつくります。"),
        ("遊べる復習","フリップ式のフラッシュカードやクイズ、ゲームの要素で、続けたくなる教材に。"),
        ("イラストやキャラクター","オリジナルのイラストやキャラクターを使って、見て楽しい教材に仕上げます。"),
        ("スマホでも使える","1つのファイルでPCでもスマホでも開けるので、生徒さんにそのまま送れます。")],
  works=["毎日の日本語単語帳サイト","旅行用 単語帳＆会話教材","生徒さん専用オーダーメイド教材","文法解説資料「に vs で」"]),
 dict(slug="manual", no="", label="MATERIAL", en="MANUAL TO MATERIALS", title="業務マニュアルの教材化（企業向け）",
  lead="社内の業務マニュアルを、外国人スタッフが学びやすい日本語教材につくりかえます。やさしい日本語への書きかえ、ふりがな・翻訳、単語リストや確認クイズなど、現場ですぐ使える形に整えます。",
  who=["外国人スタッフにマニュアルが伝わりにくいと感じている企業さま","新人研修の資料を、もっとわかりやすくしたいご担当者さま","英語・韓国語の訳がついた資料がほしい方","スマホで見られる研修教材にしたい方"],
  what=[("やさしい日本語に書きかえ","専門用語や長い文を、外国人スタッフにも伝わる「やさしい日本語」に整えます。"),
        ("ふりがな・翻訳の切り替え","ふりがなや英語・韓国語訳を、ボタンひとつで表示・非表示できる形にします。"),
        ("単語リストと確認クイズ","現場でよく使うことばをまとめ、理解を確かめるクイズもつけます。"),
        ("スマホで見られる教材に","1つのファイルでPCでもスマホでも開けるので、いつでも見返せます。")],
  works=["生徒さん専用オーダーメイド教材","旅行用 単語帳＆会話教材"]),
 dict(slug="web", no="04", label="WEB", en="WEB & SLIDES", title="Webサイト・スライド制作",
  lead="学習サイトや会員向けページ、体験レッスン用のスライドなどをつくります。スマホでも見やすく、多言語の切り替えにも対応します。このサイトも、デザインから制作まで自分で手がけました。",
  who=["自分のサービスや講座を紹介するサイトがほしい方","会員向けの学習ページを公開したい方","体験レッスンや説明会で使うスライドを整えたい方","英語・韓国語など、多言語に対応したページが必要な方"],
  what=[("ポートフォリオ・紹介サイト","世界観が伝わるデザインで、あなたの活動を紹介するサイトをつくります。"),
        ("学習サイト・会員ページ","毎日更新される単語帳のような、学習者が通いたくなるページを制作します。"),
        ("スライド制作","体験レッスンやイベントで使える、画面共有向けのスライドをつくります。"),
        ("多言語・スマホ対応","日本語・英語・韓国語の切り替えや、スマホで見やすいレイアウトに対応します。")],
  works=["このポートフォリオサイト","毎日の日本語単語帳サイト","旅行用 単語帳＆会話教材","体験レッスン用スライド"]),
 dict(slug="design", no="05", label="DESIGN", en="DESIGN", title="デザイン",
  lead="名刺やロゴ、SNS画像など、ブランドの「顔」になるデザインをつくります。わたしの名刺「Hanayori.」も、コンセプトからデザインまで自分で手がけました。",
  who=["自分の活動やブランドに合った名刺をつくりたい方","ロゴやブランドカラーを決めたい方","SNSの投稿画像やアイコンの雰囲気をそろえたい方","名刺からサイトまで、世界観を統一したい方"],
  what=[("コンセプトづくり","大切にしていることや届けたい相手をうかがって、デザインの軸になることばを一緒に見つけます。"),
        ("名刺・ロゴ","コンセプトを形にした名刺やロゴを提案します。"),
        ("SNS画像","投稿画像やサムネイルなど、続けて使えるデザインをつくります。"),
        ("Webまで一貫して","名刺の世界観をそのままサイトに広げることもできます。")],
  works=["名刺デザイン「Hanayori.」","このポートフォリオサイト"]),
 dict(slug="video-sns", no="06", label="VIDEO", en="VIDEO & SNS", title="動画編集・SNSコンテンツ",
  lead="YouTubeポッドキャストのカット編集と字幕、Instagramリール、Threadsの投稿文、LINE配信文などを制作します。",
  who=["YouTubeやポッドキャストの編集を任せたい方","字幕つきの動画で、海外の視聴者にも届けたい方","Instagramリールなどの短い動画をつくりたい方","SNSの投稿文や配信文を整えたい方"],
  what=[("YouTube・ポッドキャスト編集","カット編集から字幕ファイル（srt）の作成、確認リストの作成までを担当します。"),
        ("多言語の字幕","日本語と英語・韓国語の2段字幕など、学習者に届く字幕をつくります。"),
        ("リール制作","会話リールや報告vlogなど、テロップつきの縦型動画を制作します。"),
        ("文章制作","Threadsの投稿文やLINE配信文を、アカウントの雰囲気に合わせて書きます。")],
  works=["YouTubeポッドキャスト編集","Instagramリール制作","YouTube【たのしく日本語】HARUの時間","Threads・LINE配信の文章制作"]),
 dict(slug="interpretation", no="07", label="INTERPRET", en="INTERPRETATION", title="通訳",
  lead="日本語と英語・韓国語の通訳をします。旅行や観光のアテンド、日本での手続き、打ち合わせやイベントなど、ことばの壁がある場面に寄り添い、人と人とのやりとりをスムーズにつなぎます。",
  who=["日本を旅行・観光する海外の方","日本での手続きや生活の場面で、ことばに不安がある方","海外のお客さまとの打ち合わせがある方","多言語の参加者がいるイベントを開く方"],
  what=[("日本語⇔英語","旅行や打ち合わせなどの場面で、英語と日本語の通訳をします。"),
        ("日本語⇔韓国語","韓国語と日本語の通訳にも対応します。"),
        ("旅行・アテンド","観光地や飲食店、買い物などに同行して、やりとりをサポートします。"),
        ("打ち合わせ・イベント","ビジネスの打ち合わせや交流イベントで、参加者どうしの会話をつなぎます。")],
  works=[]),
 dict(slug="event", no="08", label="EVENT", en="EVENT CREATOR", title="イベントクリエイター",
  lead="学習者や講座生が集まるオフ会・交流イベントを、企画から当日の運営までつくります。会場の雰囲気づくりやスライド、進行まで、参加した人どうしの「つながり」が生まれる場をデザインします。",
  who=["講座生やコミュニティのオフ会を開きたい方","学習者どうしが交流できるイベントをつくりたい方","オンラインイベントの企画や進行を任せたい方","イベント当日のスライドや資料を整えたい方"],
  what=[("企画","目的や参加者に合わせて、内容・流れ・プログラムを考えます。"),
        ("当日の運営・進行","司会や進行、参加者どうしが話しやすい雰囲気づくりを担当します。"),
        ("イベントスライド","当日に使うスライドや案内の資料をデザインします。"),
        ("オンライン／オフライン","会場でのイベントにも、オンラインのイベントにも対応します。")],
  works=["沖縄オフ会の企画・運営","体験レッスン用スライド"]),
]

_ORDER=['japanese', 'corporate', 'english-korean', 'materials', 'manual', 'interpretation', 'web', 'design', 'video-sns', 'event']
S.sort(key=lambda d:_ORDER.index(d["slug"]))
for _i, _d in enumerate(S):
    _d["no"] = f"{_i+1:02d}"

STEPS = [("お問い合わせ","メールで、やりたいことやお困りごとをお気軽にお送りください。"),
         ("ヒアリング","目的やご希望、スケジュールをくわしくうかがいます。"),
         ("ご提案","内容と進め方、お見積もりをご提案します。"),
         ("スタート","合意のうえで制作・レッスンを始めます。")]

MAIL = "hanayori.haruka@gmail.com"
SPARK = '<svg viewBox="0 0 24 24"><path fill="currentColor" d="M12 0c.6 6.6 5.4 11.4 12 12-6.6.6-11.4 5.4-12 12-.6-6.6-5.4-11.4-12-12C6.6 11.4 11.4 6.6 12 0z"/></svg>'

def esc(t): return html.escape(t, quote=True)

def page(i, d):
    prev = S[i-1] if i > 0 else None
    nxt = S[i+1] if i < len(S)-1 else None
    subj = urllib.parse.quote(f"【Hanayori.】{d['title']}について")
    who = "".join(f"<li>{esc(w)}</li>" for w in d["who"])
    what = "".join(f'<div class="feat reveal"><span class="k holo">{n+1:02d}</span><h3>{esc(a)}</h3><p>{esc(b)}</p></div>' for n,(a,b) in enumerate(d["what"]))
    steps = "".join(f'<li class="reveal"><span class="n">{n+1}</span><div><h3>{esc(a)}</h3><p>{esc(b)}</p></div></li>' for n,(a,b) in enumerate(STEPS))
    works = ""
    if d["works"]:
        works = ('<section class="blk"><div class="wrap"><div class="eyebrow reveal">RELATED WORKS</div>'
                 '<h2 class="reveal"><span class="en holo">Works</span>関連する実績</h2><ul class="chips reveal">'
                 + "".join(f'<li><a href="../index.html#works">{esc(w)}</a></li>' for w in d["works"])
                 + '</ul></div></section>')
    book = d.get("book")
    top_btn = (f'<div class="btns"><a class="btn pri" href="{book}" target="_blank" rel="noopener">✦ レッスンの詳細・予約はこちら</a></div>' if book else '')
    cta_btns = ((f'<a class="btn pri" href="{book}" target="_blank" rel="noopener">✦ レッスンを予約する</a>'
                 f'<a class="btn sec" href="mailto:{MAIL}?subject={subj}">✉ メールで相談する</a>') if book else
                (f'<a class="btn pri" href="mailto:{MAIL}?subject={subj}">✉ このサービスについて相談する</a>'))
    pn = '<nav class="pn wrap">'
    pn += (f'<a class="p" href="{prev["slug"]}.html"><small>← {prev["no"]}</small>{esc(prev["title"])}</a>' if prev else '<span></span>')
    pn += (f'<a class="n" href="{nxt["slug"]}.html"><small>{nxt["no"]} →</small>{esc(nxt["title"])}</a>' if nxt else '<span></span>')
    pn += '</nav>'
    return f'''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(d["title"])} — Hanayori. 佐藤 遼</title>
<meta name="description" content="{esc(d["lead"])}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Allura&family=Courier+Prime:ital,wght@0,400;0,700;1,400&family=Zen+Kaku+Gothic+New:wght@300;400;500&family=Zen+Old+Mincho:wght@400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="service.css">
</head>
<body>
<header><a href="../index.html" class="logo holo">Hanayori.</a><a class="back" href="../index.html#service">← Service</a></header>

<main>
<section class="top">
  <div class="wrap">
    <div class="tk">
      <div class="tk-main">
        <span class="sparkle" style="right:8%;top:14%">{SPARK}</span>
        <div class="eyebrow">SERVICE {d["no"]} — {esc(d["en"])}</div>
        <h1>{esc(d["title"])}</h1>
        <p class="lead">{esc(d["lead"])}</p>
        {top_btn}
      </div>
      <div class="tk-stub"><span class="no holo">{d["no"]}</span><small>{d["label"]}</small><em>JPN ↓ YOU</em></div>
    </div>
  </div>
</section>

<section class="blk">
  <div class="wrap two">
    <div>
      <div class="eyebrow reveal">FOR YOU</div>
      <h2 class="reveal"><span class="en holo">For you</span>こんな方へ</h2>
    </div>
    <ul class="who reveal">{who}</ul>
  </div>
</section>

<section class="blk">
  <div class="wrap">
    <div class="eyebrow reveal">WHAT I DO</div>
    <h2 class="reveal"><span class="en holo">What I do</span>できること</h2>
    <div class="feats">{what}</div>
  </div>
</section>

<section class="blk">
  <div class="wrap">
    <div class="eyebrow reveal">FLOW</div>
    <h2 class="reveal"><span class="en holo">Flow</span>ご依頼の流れ</h2>
    <ol class="flow">{steps}</ol>
  </div>
</section>

{works}

<section class="blk">
  <div class="wrap">
    <div class="cta reveal">
      <div class="cta-main">
        <div class="eyebrow">CONTACT</div>
        <h2><span class="en holo">Let's connect.</span>まずはお気軽にご相談ください。</h2>
        <p>料金や日程は、内容に合わせてご案内します。「こんなことできる？」の段階でも大歓迎です。</p>
        <div class="btns">
          {cta_btns}
          <a class="btn sec" href="../index.html#service">ほかのサービスを見る</a>
        </div>
      </div>
      <div class="cta-stub">JPN<i>↓</i>YOU</div>
    </div>
  </div>
</section>

{pn}
</main>

<footer><a href="../index.html" class="logo holo">Hanayori.</a><small>© 2026 SATO HARUKA — WHERE NEW CONNECTIONS BLOOM.</small></footer>

<script>
(function(){{
  const io=new IntersectionObserver(es=>es.forEach(e=>{{if(e.isIntersecting){{e.target.classList.add('in');io.unobserve(e.target);}}}}),{{threshold:.12}});
  document.querySelectorAll('.reveal').forEach(el=>io.observe(el));
  const h=document.querySelector('header');
  addEventListener('scroll',()=>h.classList.toggle('solid',scrollY>40),{{passive:true}});
}})();
</script>
<script src="../i18n.js"></script>
<script src="../mail.js"></script>
</body>
</html>
'''

for i, d in enumerate(S):
    with open(os.path.join(OUT, d["slug"] + ".html"), "w", encoding="utf-8", newline="\n") as f:
        f.write(page(i, d))
print("written", [d["slug"] for d in S])
