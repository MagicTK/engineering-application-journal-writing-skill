# A common clock and three measurement states / 同一时间轴上的三种测量状态

The instrument is scheduled at even time indices. The gap at t4 is an acquisition failure. The value at t6 was acquired and withheld only from the training input. A short tick at t1 marks an unscheduled instant. A reported zero uses the observed symbol. If the method does not hide observations during training, omit the last row.

示意图中仪表在偶数时刻采样。t4 应有测量而未收到。t6 已收到测量，只在训练时对模型遮蔽。t1 只画时间刻度。实测为零仍沿用实测符号。若方法没有训练遮蔽，去掉最后一行。

[Preview / 预览](examples/measurement-states.png)

This is an original schematic, with no study data. The TikZ example fits a single column at its native size. It uses shape as well as color. All markers use the same time coordinates. To change the schedule, update the planned row, the recorded row and the input row together.

下图不含任何研究数据。源文件可单栏编译，以形状和颜色共同编码测量状态。变更采样周期时须同步更新三行。

~~~latex
\documentclass[border=4pt]{standalone}
\usepackage{tikz}
\usetikzlibrary{arrows.meta}
\definecolor{ink}{HTML}{173D55}
\definecolor{blueedge}{HTML}{256595}
\definecolor{bluefill}{HTML}{DFEEFA}
\definecolor{greenedge}{HTML}{116D58}
\definecolor{greenfill}{HTML}{E1F3E9}
\definecolor{amberedge}{HTML}{994918}
\definecolor{amberfill}{HTML}{FDEBD9}
\definecolor{paper}{HTML}{F6F9FC}
\newcommand{\seen}[2]{\fill[blueedge] (#1,#2) circle (1.8pt);}
\newcommand{\unreported}[2]{\draw[amberedge,fill=white,line width=.75pt] (#1,#2) circle (1.9pt);}
\newcommand{\blocked}[2]{\draw[greenedge,fill=greenfill,line width=.7pt] (#1-.07,#2-.07) rectangle (#1+.07,#2+.07);}
\newcommand{\track}[3]{%
 \node[anchor=east,text=#3] at (2.25,#2){#1};
 \draw[ink!55,line width=.45pt] (2.53,#2)--(8.07,#2);
 \foreach \i in {0,...,8}{\draw[ink!65,line width=.45pt] (2.7+.64*\i,#2-.065)--++(0,.13);}}
\begin{document}
\begin{tikzpicture}[font=\sffamily\fontsize{8}{9.6}\selectfont,text=ink,inner sep=1pt]
 \filldraw[draw=blueedge,fill=paper,rounded corners=2pt] (0,0) rectangle (8.56,4.84);
 \fill[bluefill] (.025,4.24) rectangle (8.535,4.79);
 \node[text=ink,font=\sffamily\fontsize{9}{10.4}\selectfont] at (4.28,4.515){Measurements on a common clock};
 \fill[amberfill] (5.05,1.43) rectangle (5.47,4.08);
 \fill[greenfill] (6.33,1.43) rectangle (6.75,4.08);
 \track{Planned}{3.72}{blueedge}
 \track{Recorded}{2.75}{amberedge}
 \track{Model input}{1.78}{greenedge}
 \foreach \i in {0,2,4,6,8}{\draw[blueedge,line width=.65pt] (2.7+.64*\i-.085,3.72)--++(.17,0); \draw[blueedge,line width=.65pt] (2.7+.64*\i,3.60)--++(0,.24);}
 \foreach \i in {0,2,6,8}{\seen{2.7+.64*\i}{2.75}}
 \foreach \i in {0,2,8}{\seen{2.7+.64*\i}{1.78}}
 \foreach \row in {2.75,1.78}{\unreported{5.26}{\row}}
 \blocked{6.54}{1.78}
 \draw[amberedge,-{Stealth[length=1.55mm]},line width=.6pt] (5.26,3.51)--(5.26,2.93);
 \draw[greenedge,-{Stealth[length=1.55mm]},line width=.6pt] (6.54,2.57)--(6.54,1.96);
 \draw[-{Stealth[length=1.8mm]},ink,line width=.5pt] (2.55,1.19)--(8.15,1.19);
 \node[anchor=east] at (2.25,1.19){Time};
 \foreach \i in {0,2,4,6,8}{\node at (2.7+.64*\i,.92){$t_{\i}$};}
 \seen{.47}{.37}\node[anchor=west] at (.66,.37){Observed};
 \unreported{2.82}{.37}\node[anchor=west] at (3.01,.37){Missing};
 \blocked{5.03}{.37}\node[anchor=west]at(5.22,.37){Withheld for training};
\end{tikzpicture}
\end{document}
~~~
