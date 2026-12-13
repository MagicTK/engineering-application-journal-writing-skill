# Six schematic operations for process diagnosis

These are independent drawing examples. Select one when the corresponding operation exists in the method. The coordinates are illustrative. Keep a separate record of the instrument, sampling schedule, units, training mask and decision represented in the actual study.

| Panel | What the drawing means | What to check before reuse |
|---|---|---|
| Scheduled samples | Instruments share a clock but have different periods | Check sampling phase as well as period |
| Training mask | A white square hides a measured value during training | Mark the same location in the visibility row. Do not use it to represent an unscheduled sample |
| One window, two lists | The signal stays fixed and one requested statistic changes | Give each field the same meaning throughout the paper |
| Equal weight per run | Average window losses within each run, then average the run means | If all runs have the same number of windows, both averages coincide |
| Within and across units | Combine members within each group before combining groups | Label the two sums and define any learned coefficients |
| Feature concatenation | Two summaries enter classifier $f_\theta$ as a single vector | Distinguish concatenation from addition and class scores from probabilities |

## 组合方法

每个面板可单独选取。第一行分别展示同一时钟上的不同采样周期、训练时对已测值的遮挡和同窗报送项目的变化。第二行依次展示先在每条运行内求均值再给各运行等权、组内与组间两层汇总、两路特征拼接后经分类器 $f_\theta$ 产生分类分数。

图中横坐标和数值仅用于示意。复用时请换成研究中实际的时刻、单位、变量及符号，按真实的数据流连接面板。

## Rebuild a demonstration

Save the following complete teaching example as process-operators.tex and compile it with pdfLaTeX and TikZ. Reuse a single command inside a shifted scope after copying its colors, styles and dependencies. No private manuscript or measured data is required.

~~~latex
% Reusable schematic primitives. All positions and colors below illustrate
% notation. An empirical plot requires the study's data, units and axes.
% Run pdflatex process-operators.tex. For reuse, copy the macro block and
% the colors. Place each macro in a shifted TikZ scope.
\documentclass[border=5pt]{standalone}
\usepackage{tikz}
\usetikzlibrary{arrows.meta}
\definecolor{ink}{HTML}{173D55}
\definecolor{azure}{HTML}{2976AA}
\definecolor{jade}{HTML}{147962}
\definecolor{berry}{HTML}{6B4882}
\definecolor{ochre}{HTML}{A45222}
\definecolor{sky}{HTML}{E8F3FA}
\definecolor{mint}{HTML}{E9F5EF}
\definecolor{sand}{HTML}{FCF2E4}
\definecolor{lilac}{HTML}{F3EEF8}
\definecolor{pale}{HTML}{CBD5E0}
\tikzset{wire/.style={draw=ink,-{Stealth[length=1.6mm]},line width=.55pt},
 smalltext/.style={font=\sffamily\fontsize{8}{9}\selectfont,text=ink}}
\newcommand{\panel}[3]{%
 \draw[draw=#1,fill=white,rounded corners=3pt] (0,0) rectangle (5,3.12);
 \fill[#2] (.03,2.57) rectangle (4.97,3.07);
 \node[text=#1,font=\sffamily\small] at (2.5,2.82) {#3};}
\newcommand{\vecbar}[4]{\begin{scope}[shift={(#1,#2)}]
 \foreach \i in {0,1,2,3}{\draw[#3,fill=#4] ({.23*\i},-.105) rectangle ++(.23,.21);}
 \end{scope}}
\newcommand{\clockpanel}{%
 \panel{azure}{sky}{Scheduled Samples}
 \foreach \i in {0,...,10}{\draw[pale] ({.85+.35*\i},.59)--++(0,1.63);}
 \foreach \step/\y/\col/\name in {1/2/azure/i,2/1.45/jade/j,5/.9/ochre/k}{
  \node at (.42,\y){$\name$};
  \foreach \i in {0,...,10}{\pgfmathtruncatemacro{\r}{mod(\i,\step)}
    \ifnum\r=0\fill[\col] ({.85+.35*\i},\y) circle (.078);\fi}}
 \draw[wire] (.7,.5)--(4.66,.5) node[below left]{Time};}
\newcommand{\maskpanel}{%
 \panel{azure}{sky}{Training Mask}
 \draw[azure,line width=.85pt] plot coordinates {(.5,1.6)(1,1.85)(1.5,1.55)(2,1.8)(2.5,2.02)(3,1.42)(3.5,1.84)(4,1.46)(4.5,1.65)};
 \draw[ink,fill=white,line width=.45pt] (2.1,1.31) rectangle (2.9,2.11);
 \draw[pale,dashed] (2.5,1.31)--(2.5,1.02);
 \foreach \x in {.5,1,...,4.5}{\draw[azure,fill=sky] (\x-.17,.67) rectangle ++(.34,.34);}
 \draw[ink,fill=white] (2.33,.67) rectangle ++(.34,.34);
 \draw[ink,fill=white] (3.07,.17) rectangle ++(.18,.18);
 \node[anchor=west] at (3.27,.26){Masked};}
\newcommand{\listpanel}{%
 \panel{jade}{mint}{One Window, Two Lists}
 \draw[ink] plot coordinates {(.4,1.91)(1,1.83)(1.5,2.02)(1.8,2.27)(2.1,1.98)(3,1.93)(4.5,1.99)};
 \draw[pale,dashed] (.4,1.97)--(4.5,1.97);
 \foreach \y/\lab/\field in {1.16/I/b,.48/II/c}{
 \node at (.48,\y){\lab};
 \node[draw=jade,fill=mint,minimum width=1cm] at (1.49,\y){$a$};
 \node[draw=ochre,fill=sand,minimum width=1cm] at (2.71,\y){$\field$};
 \node[draw=jade,fill=mint,minimum width=1cm] at (3.93,\y){$d$};}}
\newcommand{\averagepanel}{%
 \panel{berry}{lilac}{Equal Weight per Run}
 \foreach \last/\y/\col/\fillcol/\index in {2/1.92/azure/sky/1,5/1.07/jade/mint/2}{
 \foreach \j in {0,...,\last}{\draw[\col,fill=\fillcol] ({.25+.31*\j},\y-.12) rectangle ++(.27,.24);}
 \draw[wire] ({.25+.31*(\last+1)},\y)--(2.43,\y);
 \node[draw=\col,fill=\fillcol] at (2.85,\y){$\bar{\ell}_{\index}$};
 \draw[wire] (3.2,\y)--(3.97,1.5);}
 \node[draw=berry,fill=lilac,circle] at (4.25,1.5){$\mu$};
 \node at (2.5,.38){Mean loss per run};}
\newcommand{\unitpanel}{%
 \panel{jade}{mint}{Within and Across Units}
 \foreach \y/\c/\f/\t in {2.1/azure/sky/1.85,1.6/azure/sky/1.85,1.05/jade/mint/.8,.55/jade/mint/.8}{
  \vecbar{.25}{\y}{\c}{\f}
  \draw[wire] (1.17,\y)--(1.89,\t);}
 \foreach \y/\c/\f in {1.85/azure/sky,.8/jade/mint}{
 \node[circle,draw=\c,fill=\f,inner sep=1.7pt] at (2.09,\y){$\Sigma$};
 \vecbar{2.74}{\y}{\c}{\f}
 \draw[wire] (2.29,\y)--(2.74,\y);\draw[wire] (3.66,\y)--(4.14,1.32);}
 \node[circle,draw=ochre,fill=sand] at (4.39,1.32){$\Sigma$};}
\newcommand{\mergepanel}{%
 \panel{ochre}{sand}{Feature Concatenation}
 \vecbar{.27}{1.94}{ochre}{sand}\vecbar{.27}{.78}{berry}{lilac}
 \node at (.73,2.25){$g$};\node at (.73,.43){$m$};
 \draw[wire] (1.19,1.94)--(1.84,1.47);\draw[wire] (1.19,.78)--(1.84,1.22);
 \node[draw=ink,fill=sky,minimum width=1.05cm,minimum height=.62cm] at (2.42,1.35){$[g;m]$};
 \draw[wire] (2.96,1.35)--node[above=2pt]{$f_\theta$}(3.55,1.35);
 \foreach \x/\h/\c/\f in {3.75/.46/azure/sky,4.07/.94/ochre/sand,4.39/.25/jade/mint}{
  \draw[\c,fill=\f] (\x,.89) rectangle ++(.24,\h);}
 \draw[ink] (3.62,.89)--(4.76,.89);\node at (4.17,.53){Scores};}
\begin{document}
\begin{tikzpicture}[smalltext]
\foreach \x/\y/\which in {0/3.37/clockpanel,5.25/3.37/maskpanel,10.5/3.37/listpanel,
                           0/0/averagepanel,5.25/0/unitpanel,10.5/0/mergepanel}{
 \begin{scope}[shift={(\x,\y)}]\csname\which\endcsname\end{scope}}
\end{tikzpicture}
\end{document}
~~~
