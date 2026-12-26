**日本語** · [English](README.en.md)

# 検算の実行方法

[研究の全体像](../README.md) · [原稿と検算の対応](../docs/provenance.md)

リポジトリのルートから、目的に応じて一つ選ぶ。Python 3.10.10 で確認した。通常の検証モードは標準ライブラリだけで動き、外部サービスや数値最適化を使わない。

~~~sh
python checks/run.py core
python checks/run.py lattice
python checks/run.py jumps
python checks/run.py
python checks/run.py --compare
~~~

引数を省略すると全15本を実行する。`--compare` は通常の検査に加え、標準出力を保存済みのログと比較する。Pythonのバージョンによって表示が異なる場合は、差分と各スクリプトの判定を分けて確認できる。単独実行ではアサーションを無効にする `-O` と `-OO` を使わないこと。

## 下界と達成例　core

[出力記録](reference/core.txt)

| 検算 | 対象 |
|---|---|
| [check_hand](supplied/check_hand.py) | 五面の候補、行列、鏡映、ノルム21の二つの型、等号数の計算 |
| [verify_ico_two_faces](independent/verify_ico_two_faces.py) | 零の辺を許した局所配置48通りと二面の射影式 |
| [check_icosa_net](supplied/check_icosa_net.py) | 円板用の22片、20面との対応、内部非重複、連結性と包含 |
| [verify_ico_diamond](independent/verify_ico_diamond.py) | 42角形の非隣接辺819組、面積、正方形への包含、格子点と辺21対 |

最後の検算は正方形の最適図用である。一枚被覆の結論は [前稿B第10節](../manuscripts/containers.md) の幾何学的な議論による。

## 枝と格子　lattice

[出力記録](reference/lattice.txt)

| 検算 | 対象 |
|---|---|
| [verify_ico_shells](independent/verify_ico_shells.py) | 条件 (I) を満たす等号点を直接数え、648本と155,520本を再現 |
| [verify_ico_period5](independent/verify_ico_period5.py) | 法5の全正則類、各類の正4単体、2倍の類との直交、7,776本のスカラー直線 |
| [check_ico_branches](supplied/check_ico_branches.py) | 前稿Bで使用した短い枝・短い周期の旧検査。改訂案の下界に対する補助的な照合 |

## 二つの跳び　jumps

[出力記録](reference/jumps.txt) · [補遺Dの本文](../manuscripts/jumps.md)

| 検算 | 対象 |
|---|---|
| [check_left](supplied/check_left.py) | 最小半径から最初の跳びの直前までの構成 |
| [check_mix](supplied/check_mix.py) | M1・M2節の混合型に対する定数と不等式 |
| [check_prune](supplied/check_prune.py) | B2節の候補排除。[整数証明書](supplied/pruning.json) を読み込む |
| [check_corner](supplied/check_corner.py) | 第二の跳びの左極限で使う構成と変形 |
| [check_first](supplied/check_first.py) | 第一の跳びの点での42角形 |
| [check_support](supplied/check_support.py) | 三つの角度区間における幅の評価 |
| [check_germ](supplied/check_germ.py) | 第二の跳びの左近傍での恒等式と微分係数 |
| [check_right](supplied/check_right.py) | 第二の跳び以降の二つの族と切替点 |

検算の対象は各スクリプトに実装した有限条件である。連続な配置をこれらの候補に絞る過程、極限、被覆の議論については本文を参照する。証明書の再探索や旧スクリプトの描画は通常の検査には含まれない。

## 比較図の再生成

~~~sh
python -B tools/draw_containers.py
~~~

[生成コード](../tools/draw_containers.py) が二つの達成例の検査を実行し、同じ座標から [比較図](../figures/containers.ja.svg) を書き出す。SVGの表示用丸めは幾何の検査に使わない。

## 日英のページを照合する

~~~sh
python tools/check_docs.py
~~~

[文書の検査](../tools/check_docs.py) では対応するページの有無、リポジトリ内のリンク、節ごとの言語切替、数式とその出現回数を確認する。数式中の翻訳対象のラベルは比較から除く。本文の意味や証明の妥当性は人による確認が必要である。
