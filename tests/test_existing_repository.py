"""Tests for --check and --adopt against existing local repositories."""

import os
import contextlib
import errno
import base64
import json
import zlib
import io
import itertools
import re
import shlex
import subprocess
import sys
import shutil
import tempfile
import threading
import unittest
import unittest.mock
from pathlib import Path

import bootstrap
import validate_templates

# The `## Project specifics` guidance of the v0.5.x and v0.6.0 to v0.11.x
# templates, which --adopt --replace-generated-sections removes when unedited.
_GUIDANCE_0_5 = (
    "Rules that apply only to this repository live in this section, below every\n"
    "generated section: product sources of truth, prime directives, points at which\n"
    "to stop and ask the operator, and boundaries specific to this codebase. Keep\n"
    "them here rather than editing the generated sections above, so template\n"
    "updates can be applied without overwriting them. Where a rule here narrows or\n"
    "conflicts with a generated section, it governs this repository \u2014 say so\n"
    "explicitly, so the difference stays visible.\n"
)
_GUIDANCE_0_6 = (
    _GUIDANCE_0_5.removesuffix("visible.\n")
    + "visible. Put stop-and-ask lists and prime\n"
    "directives first in this section, so they survive any truncation.\n"
    "\n"
    "Keep this section short. Long reference material (architecture, conventions,\n"
    "API notes) belongs in a repository-owned skill under `.agents/skills/` with a\n"
    "name that does not start with a template skill name; narrow a template skill\n"
    "here, never by editing it.\n"
)

# The exact v0.11.1 nextjs render of AGENTS.md (name "sample", no Postgres),
# from `git archive v0.11.1`, so the upgrade test needs no tags.
_AGENTS_0_11_1_NEXTJS = zlib.decompress(base64.b85decode(
    (
        'c-oCxZI0YXa{bR!q%nY3lB=q{!ooJXg~4hx+F4;GO`|o7{b3kp7MWF*(<GCVNmi*A`mu-b8GNukiQkJzve?}t+k&9(Dkd}I<3+@a'
        'NWJ=p_1b**_J?;LuRHg7_&KfZ-gUz|j*UxZz5cc+zA--?d@}g^@yDOcaB$`$R&IVy<{U<I--T0A$cm$j$%oDyY%<&E?7i>yraIVe'
        'kFEaxxBoJ)Z{MYrsX}+e5m<>2wyVv~H_oIXj@2+mXIgtUwrNc5cRLr&E{2vTMKeU}JMLNA!EVf*v$cp5UE_|n8_a(6wKKjmWfyAq'
        'pKYkA#T6C1s(r#gp-NY!c@|v?&C%7m`9R?*#BUM~jjkF(Jl}AiHgqAnJ|sD(<VL0GZFLVLiJV;+%+{HsPksv}@^%!d4<?2%Jjdf5'
        '_AsaD2g+`{Gb~WMjrpU40JZCJprtjqnXg>hWOHttP~Fq)e06Z0*ebfUt!uovJ*zy};aG}wVSc}Z>4vYWpIpSEtHy7y;A9u=;Ig}^'
        'eS%9%nzao_O6mvI$BHLR=$bQ+ui)9isYS-F3T;d2>g?znlfTJ3ocwT5@0~)tH}}r<`sxs!Ggaek2Yp`=g>OH8|9@eykKt#y$BZcp'
        '@Vf8KT^I)!i$Z=T)A*xe!1g_S9ik~ytghtKN*u-)Z!JNoubO9N&yQE-^9{~{Y^P8}d6bNW?-Yp;3BHfE_WL%eVwVSm<a+0Z>Hx)8'
        'rm@g@5O^1@8!R6S{KZps=zcSp)_<lb?Z&*@DFy{<p6CM-Q)PF%(9{=YMdl*Q?7K7|09Jgdv6a&u608F#O%Tc-4K_^%?<K~^4CRN0'
        'E&=FxPnGdPKSqe+u8Rf6q9YI?ivx(x0~H0hhm!*|smIEsKzQqui!STbyUOo;RkULo)IX5L9AG&!1e3;i#CIEd`7Z#8Ag8-n1mAyS'
        'zQ>_W=v&&FNZK__J8upSA(93=j46jl&I#q++t=TJcngm+<|XOu{9g0Tn|B5wDa&ADm<Z^Fn{B~|jL#MUyGHcc#+0vrc>D3EPn)(b'
        'ks@LmHs(*j@SN6mp@M(v8#DIsG4ye1Ncm9Nul4(=;f*6>Xd0>x6yjY`5}D7oF7F2${KeCL`k)FuL>z}hi2kn{^AdH4V*sQYqd+gZ'
        'Uq+lNIwI^whUMTJE-msiybH{<zJo@zmeU+f&q43%faj3T8lYkHozv6<kRdlQRi^?$-8W94Wxfv*MQI4VY2ibpg)LGTq=NCF6i;%s'
        '=P51I$`HECc||^NV_siGg5b3m8`S}Jk)#@ft(o((_F}?oW|V13fryUbD2I+6#IRHo0`1+3X|)MwqGiRTaRlyTw(*Lp0@N<@=yn`z'
        'ju=5%?>Zb?d8c@q*NIv?#91ne+vr%B=nD54d6j^LRjd1r`A(BPQnciH%Ap&cADqhFGAvfGZI?to25Anw6@rnAI@?uFBta;T2*0zz'
        'W0pze7!(UURZK_vymf_dQJw(OKPwy;=eM@=JEBw8)4`JTp$1aj{vhgHN?V5?@usNN*DzeYhEE5mG`+b&KBCVVO28?!!7o}q>B(I7'
        'Y*+Y56h*C&k_hLR5a-mRzVU1Bk%Z+WNQ-6u%DCPX6BwPEC^|-8AN`TqC)AxvcSMv90pL&pkaaFcpeRmdH-u(oe(=K|$L-2|cyqf#'
        'u0UKNW@|Nbz~Kw=D%;zwZ-8B=m16nDs?adOdjf_fk|}{e&uKiuVM#P=wa%U%Wr5=Vn*|idszP=Pi5Bw8fzh-`%h}!}7>ms%1p<ZO'
        'UwKC^;CWy|t!;|hF@fXt-VO)YhHOBwzKsAYzUs$x(CVLU1_<&qH_7SJ+}_b#Qe>HL(%APQ=0E~N*q9HD<7|tA7MQPSESamDvO&Gn'
        '5QVXWvyjD7!bY>2qA{pl8&EbRW86T53Lr?ku_-E66|8BPxN-!{??Nruc#89GX}g?zq}0S#<U=@+8R>q}Elv^BbV2xYS4;^vI>vos'
        'c0>%0fY?;*5LyW)uMS44=$3V3$J{IUs0pZ}ZG0{Mo&$G&$qGxh=_|QWV&oyXv9%`0ZePqo5SJ`qFe=iIpY1Z7H|Pq03!t;NDLqzx'
        'mC;e)z(F&F9JzE>z>a5yOeb5x#FbkUPFyPWrAEO(#wDtcuE=M7O{l*vGW&OOJhQiosVp_;E2s+dl{7sF@CSSEl;cbx61o}Q#j|qf'
        'KVSX*Z~qNyQSJc#>GujpI{EN?hCN=py;Dv}EV<8>>m~ddbj1U@2fYR_wUC0XfO-$Nv21peXcSVV5Mq9_AYz5x2`NMm6c#ysl3H!>'
        'Mz)3t{y-XXGXMT&?!<6#e)=EJ4#Uu=>#M8N>9na9D^#+y332}%#BezG?wNq^`89C8B{7Hfe!|!3T1_J+@}Fnx@E0;8{zMJ6Y_!T%'
        'Q6f$4_#Md;e{M(L)bf_srO=ame-c6zdX?v9Iu#}9<YGl|v;H|n2f4nqj1AKYzV)Go9bUY6{SHQ6D@Ky}N9Lj(IyF?N7cYdKXWuJA'
        'T4d+wB^<Q#5vqjV3XIm(g|q?K5jgZr^{CbopT4V_5yi?D<(sg6Er+>!{oVQ6ykeR8);xQKO<c3?K>xmdZe9)eb}j8@b7qgnr1fp7'
        '8Zbal<jX~=Z<kY6=377yH__(CQq=_eNM0npH=VEUbphLva(V8&k9=p~kx^6yotSg>gh&m_gN^l?4J?fL_Om4|M8~i*vtYzNnM_u}'
        'Jfl?Z^8sXmZUJ<PwR!R44Yv544PIuof6th)9;j<eS@asv164SZ_q=)kZd(5G<?sIGcfbADm;d%pd&h*Zt{T6NVH<|uvqq#%-fy#q'
        'cgF2yzaOzb5B{}tr75>QFZ^)(WKG*|(qVf1<I~4s!!}8kYb>3=IEvYeR;dB|u|bRe2o<xVfh6O!rQS@*YE*78FWIpa6Jrkxb?s6W'
        'y+lX4k<`Ni1#rS=9b8dNtvj=+@IxHc)w!3|DTo9DTvV1N+rgT}X}w+-FF<<H`~v-Xv0FkO{{K}}Z(eXCNj|p=Ny(w_azXrMwCS*x'
        '(pi%i2Xm)|%G~M?&B0CBBdaip=A7J<f%~CB%%fsO3r&V7G;9E3o3ZW8Kd&Z>U3x7!&TK=Cg7qFPhAC;n^(0sco1+__t5<F<a|PFl'
        '3=O-2rI<qt$!AxZW!IPDhL*b9hH%fm@g_&k$)T`xGkv{OM^MlKfm}37zUEdCRuk67RzE69p1a(JA%W^{_t80FchOx2S&V9QRu!lc'
        'yu6xUIAJS+;}+#|*H{hkz3r!Q0z6qHY|ybL)+Bm+q=Ak3VMN%|mg+U377MhYG2?*9DUV5)PEvZqfu%|KnI%8OHWCaMB+cyu{yj)%'
        '1wwbqqX3IiCMjjZ!X?2F*Qgzf;UW@SlfpCrQv;*xiJGgYT$Wpn8|~4H2lNi#*lpthjiXPbT_I}AXSFv0Y-m8KA3rgQK)Yc0E*<c4'
        'o~3aey_0uPLdst_hvDF8ps8{A1~~zm6w?erhY*r(ao#;)H*YS%imrk!AGda=G+{3{_zMmJERN)L4|V{y`5M(H^;9}dN{of%nG52('
        'cxj>2O#WJDyQG{P9zv-BV`mY^o<yJ8m$MMhra`)&N4A(qVpb^6g5un;u{l!)nEj%)2U<?^%9?2hP2Oe3aS5jBFuX1sR-9Lg?xazq'
        'ip;4R^-t_m&NHDMGgY>hM&T{36^|De1N$10NB5w~$_p2B0isn$pM38!r+CtbrFpP|sICxgtAd-M?xL%SGI?7q&m|w>^z_2qPYf$r'
        '5zZF@cy=*%4PC!zqNbWLab}tAiX9W(M`5-0cZn;J<R$X46XFW3G`N(>bC5-Mf3d~fwV^@5Hz~*EVAH*EzX-`FPOfRDxyw%YFQ;TX'
        'jz^Kw?#Axnbe}z2YllTcMIkK;ht9V++Mo~Bp6HX^0n8zc5v)+y7|pRm4kPl|y(Z;U@HL~nB0Q(DNe-kuqyUE{TvMLsetn{MQJN*1'
        ')8c^&i6ygC9MVM@(a50P6?{l1aUhNpB#HTaBLKeZ^RbL*>Ev))KMogbW>!iZNH)NcCq`#(B{Ol<Jx+%+&y__glo%2j(oD0@OA}d0'
        'kXK=B>gk>%j{zCuQ-C(sx5V|>O}kBjM#ugERy(ZS*`*wcMe%wuHCKKreIOqKOhTS>)PmlVUr1XdA(UrIl3oNQs<W-d-ubl~lW%ua'
        '6)oE0dM|^R9MgBM;w6*Uaie1w43JMF<sMN=7p^$8mk?V_(&i!0S=G-DnnvG+y14c^r{|zEl3pH6`SISKJ|b(MrW(jxAYSJ@ySgb5'
        'n@axl3r#=7sPFP!lCpDh5{elrP0k1#vLT|h%VdHKjq*uoQTd71s9E#eM#*0~6kXp6GVsn|=0D$<x1ZkQoB6Sl(Q9QgMv~<)co*jd'
        'Y!vfTd7mBPC!r3qgn?@w{P_lW^260)NSaIbv?Iv1AFdapL%fm)plCZ#2AEb+vO>JMWVOx>nun#_&3h?nxZZ+lLQ$;4Uex$%-e`Kn'
        'aE8z4H>FEm2tD13F65FW7ehdaYxmMkFWffvjKsb_0Dmu?GUak<^=mfIlK0m54YH}}QRqTrGtDm_`eC`em|T&c>786kqYOJ=Hz#}6'
        '*nf~_GbrTxL+INQ92*js`SL?qKtp=Bjp4K)W`BN{M>Y>=6at0Em5&Wl&Zj-&b=~8~*YdQSva6CWz(=MiM<jGmH#c9jPUFU@$<g8D'
        '?VZNJr+eQtsMKGkQ9bXlzi2Cv_{@C4Gju#A|BFxDab-CEmJpL(Mcb<{kJ|@XuNfIDrnD}h?^>i?Mz)UK@#>uQ*Br0s{GPX9cs|L0'
        'IpvwhDUX}&=1e;i8g3-lGs0RfQ|l?YJx*(q%CVJ(#Clr4)+DF<?XVH+o!r}PC4Y-9==t1UFqzLKgyjb9Qc$=~zFS|uTkA!nzBGgp'
        '1y1q}hZl@;a|ukmJ$+bbdX|l)9pV2<n)&vxaK0~k;YN+r`*{+*(woF`qZ(ex!*umZ+S;p6e|q=+JzKkp9_p?1bkCWXVVgNV`d(b1'
        'L&irHV7{$h-rlYNW%6yALlqb1n;&0K877wm8NYxQavaa<;ig-dBdJ3lJY8f5ohTM`9B=NVVu3y^`!B6yTlQO4dg)1{S#l0Z=mfn5'
        'E#$&NIMkwZlSr8=-xKK}$~JI1hlY(YK{{Ma(}>FQ;z&&9^QeKYnHX^1wA~o(cdg;gwF=PL$P`3IzyUl+?T`l>_Nfpnos?qRE<JGx'
        '`{QI;fr|?}R(TJX{|ivb%?%Q0{=Xlf!=qk`N;K27=qK}So4BR8xJ9p$pZZ<TI8RsNQsCj)u9_y<a`!wuxY|DeuAF7ao%<x(G_^F('
        'Y^)BRQwg~<T>jsi0@Ox%>vI7dsF9G0<<)&Sb#6+GLj9kFM463TFf<hL^Cd0}6o<(Ple6<~Tz-?i_T*`yl(ow@3NxZO1o$6QRW?@'
    )
)).decode("utf-8")

# Exact v0.5.5 nextjs/Swift renders (sample, My App, iphone, XcodeGen) and
# historical docs from all release tags through v0.6.0. Captured from git show;
# compressed here because tests must also run without tags in a shallow clone.
_LEGACY_FIXTURES = json.loads(zlib.decompress(base64.b85decode(
    (
        'c-rlK|B~F+b>^!ebgeZ*clVGKCEG(;wG>6kj3siGl&oxJQUazMJp&O9v;p)C+b&n-uYG{6eTIFoJjtH#JLg_p^b92@m8xW;lS)~`'
        '?#9Laaeklgocou1#bwzH{k_xdFZY`A-S7kcy!Xl9&F9%?&%b=}@>D;Z^JnvJSC@S@pMQGZoHxJ7zPYOUO#c7nt8cR5s?1)>Zx=uG'
        '*}mOnZ=3c8zv6GM%dW55Cc7&7?4m1+w^ehQEw75^Qil7NfBrw&)3X=-EL*nCwY)}tDgP*%Rkp6`GV6zKw;Xm|nQe-FR@8O2s@ChW'
        '%hp}H!MnO_=!&Yrn5$wa7TN2vSaCvKS(n#EGh~;$YE@=cljTjjD!<>fE3D)Mi#u6Wz5GwR>`(ISs4M%nzAjff_<+e{5+C&P(ym+%'
        'ZMT1daW-w!cICG1`JNmD<=M7azLkyQJezjNF3Rk>>Z=P`gbjx&ZQHDC+u>NgUdtHSO;-(=d(rG=2Ug`G`+X@BSe09OVS(MiVAZnh'
        '7jZ)`>UQ}STaSl_vf*xZ<-Ay}<k5@0&Pc|%&bhyG0M%MHZ+Pzp^kpYMI;pFR6FKU#D~8ez9qaGqSaWRbroF~ot3g*(@GP>nsrPvO'
        'QqFcLbx(H9vfXSjyOkaFlgvJ`5pJsCO3&}6?cQc@%W|ua4qaJh%epKYu9(#L{N?9AO^e&E{Xq^X+x0eyr`v7zy4?+BhhOopKC7#1'
        'rG;X<l{0U<EbqJJ3I8?Y!Qs)f0>r5gXGi%K|2)Z$7xE^V;Z1wqbo{Q*3OPh2Ntu@rL07D*%T2HA8@~W;&e!Fzypr|LvbvC^52W++'
        'W>XFYz9%E_#8z$d!H{jLcbLp(k-b<eHInEm(4o*|zbw}4wqA`3=B#a{oh-5+gcoLbsxFqL4$;dN2~~~MWFKTQZlB4MJ(wlZ^>oK`'
        'q3-T2mMsr#cb&|pJUwp`dh1FMrOc-kg4z#Qt&sX~Qwo`4Ewij|LG1d?xSn~xEtl20TFQ3p`azFLW|LjX{$)d(^}Fs`K3nL4e<w6U'
        'LTbj1;Wxj?K9@Jw?RJA*2WhQql|`Q^!;u;(frJ%i*rY9pCUB?DM#N4r?0RD?lPCG>=TATX`guN+!w;fGB*zYKBB!d@!cRq(t*gsj'
        'rwoiwpS_5a$z&e<l^mbEx)cf!A`;2<MO))*h=PqwbuMgP)LH)Y%jYk@d9&E8avmw<A%rA%;t#?$QI@V{GQBWd+t_mcv@3gXpzNbC'
        'pU9T)uH+al%B$kK63&~EDrMGklovI&zG{SU)<P?@=@Mq(6D+#u%klZ};#s!a%1Grz>YmF`{UG1nu|=Ee(zXV}V%2ic!g{iXO6T4e'
        '8#^jJ@$V`SjDEFjx3YJ;;i~PbKdZo_$PpnXT(R7BWH?(r7a}re2bnZfHGYco3tJ=W-BgWiGfuoz9R*sI16f{S>pIyUVSruLlqz_I'
        'vqUySRSB!fwr=Z^43&M}QhfA7yUjL2wIUTSM25?}WYHP7c2lk@yk-NbI<(FBLd=P8Tx3tjNy*$-6*p?t%H~k5bZxPM%(o5TKAu9N'
        'hMx#IZABJd^R+wBYJru?lrH65MYGiH9tSdm#Jm=64+qIp7EUfZynD0LBU>0>z3OCoLVhDnujHsN`A;4ZXlwi^TNc~mqN-*3rAo=-'
        'x~S>``VbHIy9?QJITCplHNZ`~6Ipg4>StZa8mM8aMy6ZJ|Hy%s@5<#)X^66-sBQ5xO5M6H>#E;y4LEXHhlrA*5$UCiwW-M|wz~$3'
        'Qf4p|{o7ttu1pBF#s>BUn6tXP8fqxyot$paU~=4Q2FN!iTeEhZQSCvX?3$(&J>3@~Kh{Mv7os*PTgpyX8+=Y#D#W!BlLb<%-wG$I'
        'jQ~oMEf(QPdj}H+bwMIwk)XA<TM1d{nxR^%<*tU@T~@uCO(3$%z_LQ5Re6IchNZ8#)24OSq%hhBm0B92-LRJA=dy&Yu%^)HuF+r0'
        'hssAna3k%8_m->hTKS!POG1>j%QwpT*K%qr4qaSg3x?ZzO}SGx8pozm?hDzQaK;(WOdgYo!qgID2F4BTlo^D87)EU!7u$<jCiK^;'
        'nE~5EUT_0a?RVR4+sW^qWUUB=?xvDwdkBVRsiG{%Rnb^rRXw}*Mh*_FN(PaWGwE$y@*<(wwVdzOyxf<)ZAzksQt}V)0h26255kh5'
        'I+ZP@%HCqNCynSxLh~Z1+ioLoZzgPV>!lz770kU*%V>K?+O(fh?TXQA1FK*y5);POAEpp&aEy)Z!HEbZV9q$XQZ*rV-Sm!}REfp5'
        'V$H&Ojq(73sDw>lz}#<TZXLy8-_oqt=Y)D@*$u6MZC8j26x}$R%uj!}E=0KQ<J6KFnc%`Ixb`!ZezrNbB${oBI=Q7pXQN*+Qtgyx'
        'Rlb=$Q<z6HJpwhHgWz2S@+D)Aa?-d3)7D3OH9+HR`zs2~<ospnMKAVXuZ!35Ght2HIUEs2lHZt#5ch^I2zCY<v~8C4u8%fGLL>G*'
        'Z2vWesoVA~sdCwNkc<spT=o49i|Irp$iIVR3gkT9tC{FR`Hj53g~ckW?N2+J5^6k%ak>+Ga*uCCj$9YZJ?AGXsuz)%id-H4o%~qe'
        'CVV94cDId2hKKr-UEcHubQ1T1@<nVNp>Gj>SgWXKQjW679lQpiB%X^5vEJ30ETzWeAx!&IvG)cg@{#v%k>~bGO)Lrtk+D^Omq^f6'
        '*sqHCu@KKiSID7ryLO_?jC?VSsENA3AcwLfS}t}jGGHT12_g$Wq%m*$QB0UY4=XWfw!8jHiG>=(c0*K*D6Gr=P6eW5I?)6Z6P&#8'
        '9y|86I_k<GYL?;D;`?l8bjkRJCrmRV>=kD#ewF(C>WoY$Z7fHJU)I<qqB@FSnI&lnD)1*|usBOm*4qpd`!TvNI?9q}lbmui$f9xH'
        'tMsDC#0Ck`_oP~(s-;L<Q!&MAMN-bf#FqPsftMN!=S`rp3~r#gcEX$mekD3)X;xd{NBLT<6!9CNFqI-Z9PLJ#Nrc2A`&J!;WCmiA'
        'RckOeAHc~`_Q^uTqrOzxJBCtVzI9K;@KOqu&0Eb$fJJ<CA#N|!KIl|D16h##p@te5Dlmy?$qr_FM{`R?gu@*j5!%8l^{no+hUpcT'
        'bl4_NvJq!Ez31Wgh=7Udc&Xc#+QRtdw>>p|L-%hgpj5&3C2YZ|4Na@Xf@$-<Y+x8(%SsqENardvBHP;_jx;szjAnu{+KUgj1TkBH'
        'NY+zz^d96;^}YKEciPMK=%zky>WC`?n>Lek5VI9hk8e}Q0W`toR72z~TGimG9uiGWl<eE!JPB!w^(W)?Zz~w-h&d%Az%|k6kywW_'
        'p#^x-8fogMUUPKQO3Y5^xhtV)s9a=LI!pB;#2^xB)6q*t2x26Lvb$zTE}l2|A9F9J&KmSa2U1DoS~?rN#x@lWiJpfD3lV&s_;)H%'
        '+g1#nFRS7AyNg-&^|P~C_UwhYwc<3dQf(GzcgyigKM+n=C$(r)I;3tS7D>0SRCieSA7LBY@B=SgXytEo!vlZ37Kd1luhQ))VSkD6'
        'P{m<U+>vwOUkEAehIYMvqJlvTdm|D0pNXgh^?};rJ`e4VRH32+ZuNzDh~+v9)~yN#8v1-iwl2$BZ2Nb`Qq8Dy*cpRN3;GKtu02WH'
        'GR&O;E%E~Y8I~sWUR~le)GSW<P|gElDHBTGZe=(G{LBCr`PrDd5*8>6#CFQ%Tbv6+H2qanW>?rEJ%6=|WvA+*+Nd2b`hePB{-p7U'
        'U6+{_VEWV=loJ#k+=Za*TK2cz^RWJCL1Sb8BA)0}ddzOwmbB%@cgmifV!U~F|Nc`1xjD(=0wJFpIB`Wh)fobyWW7XRV6(uC1?hIx'
        'F7DqyZ!(Se%63sbU$l(1n#k{Q*1M(xW61$D3`mHvfPFr{H*m9fO2WqsM`JvV$;naOo9T}*mywapS(H6GzsG@WK5~q*#|4ijP{yX*'
        '&?U$)Z+;@aD;>S|0+Pdo@pD**HN@n|pz<#{f=l@R>q3kVYz79BJzw(VD-a2HRvql9`eCYy8NDpkV6_-lQ*7XphiroUZPRL?3B{aO'
        '3dAYYwQQTr4@0zTd&wcA;+sN$Wa1rjEB}V4I8pp#aYzdE<Pot!<Q$4CNRincG4BIgUUvsFK5oQBEeWv*rNHhI{;Hw7W3WVaOyn}%'
        'Jqs6w1<~Re#t6efG6(b{rx#8=#CvV}wBcJ-%{7T27$D2RIHMZOSSpRA7%2&MCwN_%K4q)|Bbk$Bf*NXiZ@c-&L#tp6(%!#+DmL1t'
        'VklOrO4Z$xiHIc8)RQ<cGmw6NRcskkPBhE=#qT0U04<=dmS?}0L*HPwt5SoS)cagl6}bu#mQ6WmW<=C+SCz19u(4}(Vi+bX$8bEh'
        'Fx?)}F`WsXTGfy^8ubd>Dk}w*nCzFulE@a>7gY_r19DGSX|b;Bw%)<Z$EmMrNs6kY`vbO@bGX`Xp>TUdFkodM&;e0G@?s9<rWr~9'
        '26C7*Db9j?Th?oaLqHMdP1w*N-OJJTsoTpm=+5Z)EU1GkhH0vHWjwFGzG|`PS-^`|ic&E<N*P99z{aYVpMsL)2Upc4cJ!j?NM9jI'
        'vl3>yfSvu+I5wmmg;84dJ~yz!;D?J!5|uLbJulkTewK~-z*{`bj0ZS=E|x0^N5mzJ*z-mX1(~2ea2aK~asU>kMtiv;6G0PVw=YU1'
        '5-~`&Wh?HLkX$R<qY}F>gW(?HOTsF`dNPE?sfw^-%%j9SjMSO+GBqo!qzb#m8)<rFSy@u#(DpSWDvU4IBPm0ZW1PL51L@5YO1C^p'
        '`ySd6E21X75jjEvVM<92gXmYP0cjo*xIJ=gky@t~Fam*$rX9vAZUq!DuLd@+Sih?h$0W~hg)3)cOuWc6ATeWvK&=cjT4hIrsS^@c'
        'XRl$eYHk&x!sLUxw&hm1_G=_D66^o{7N^ox%!RDdMao$Ti@t;A>OuKorCfB|w3~L<Yrf=(%wdTLlL#V2(`0kO_Amy`C5;b*fRX@j'
        '(WE<Q$(JAqEYh;d!ibCrhZk{w#5{o|ECYtDlVuIShvFFTEN{Y$q6n!ioS+!Q?Ta<ybF|VapT<z)=uO9`iXdk0P7jesr%r~9t@$BX'
        'PjMR1rpgrXAgj1J!+w#yq{VTu--^L`xc-?@i3r559aP0x%5gliR)$ok(ySNR=4CktUE!xpv#mtKRGOoL2C=ujZ(4tz<hMTK6yTrh'
        'R86eKl#gs;jswVr3X8X;#l(zXC>X*bj`DT&?&M$o`Typ#EME&Jguj>a){_4?jyxdGoxRquE~u(}w=B2nQTNag6YED7rwId24dL)g'
        'P7iKU6DEggS_}}T=aVE4FTB72q%7*PO(HH~;$b76ar7Q(7v`h?@mWOX$h+;^e>%DvhHZa(a&mKXvsfm-(8=|Sw!1tAHelFq%Oeuv'
        '@hL)|z-Y)Gej^|Er@BAfr|MnYBK!eN4*uIwLbe^!?m41v_z=-y{P$v4)hj+$>2GDR82k-$#O+pR^d!7CgSzgPAasVPN+lF1d!mSH'
        'NE%hF+zc^OU&v<9m0tSnmyl5FwgvD*EK3MrqXJWbV<<zxFw7q_Lsda0)7q3Fg(xd{;Gz=9uoYD`T)6yMJAcZzm8<z@`_o+KMKlM6'
        '-DNe{+khLP##Q2>?tu$@I7IddA_$*mN1rf3GKWv_>2dbSAfL{OW2*On4nY`xnp=)VhSA6JAnEaQAwfLNg{zY*n<ZMbps;1gys4IN'
        '<8NqC=jnSn9OK{Bu%j`sm(P*QvG4-lWf`C4Ko2Q+#cC1i;-6$OBG|3wfO1fOV<YJEaJnj2#h*uvwGVkPdYT#qp%%C*<OpCgivc$1'
        'v>E@#2n?c;yNu6;yVNP!)n#;RpULar89m(EeSUds^KIY%J0w6+3IA+9&26x{04d-x8xoTaHdDD8CB&&_JBL2l^)TPxPeAY%)dGty'
        '*nsfoH4MUMU%k+`-8Dvb@XK4PdGzS<$B!TW`q6KGby-3J&zE&I?^<!o|2vd(zp&*lgnF-b7wK|e$p$2Az4hww{g3V-fpbL_$Nc*2'
        'y~BNd_WqGJ+eLqcK@3+z(9f;?1P3NesRAIxOzT?&DjSdzZhTaug&1LCSFOr^*;QMMW4s6uu4wE$eIXu5(J|46qX?ioXh6o=`vXgD'
        'hPjnA;I4LJH_TyO7K%7%35_c>xGSeMw41;sBIuH-AQ6WI{1CFjRG;GXib4P@WJmdYKF^QI5_z5jCAOmRA|Hz!J?ro|Qu2Yt6A>tH'
        'yi-Ii?sF{DN@vNM`s}Fx)2<MUn08h6tL(M8NoV}eu|D&Q><z-4A|WO_Ld!RPbN1TIuVg^AcxA@Du6H^*DT^pKhDITW<r(hlKFWk|'
        's-X@<4ZVJc4vks~5|F;DdTkwY{viiJF$Jcq3vprPk&Wza^=F#IAUzrFVh8j}M5$y)<>GRoK%k6z^)xf_9#dRY?DO4Lehh=1d6k;('
        'x7iM<9k!&o3%`7SoMTKCN(FMoh0SPhGqp(^6S4@)#%3qxG&0|C##Ri}$g*W-rN$fvY!-bu8YuLbWHvQ40fL#;Wy9zx;0KMmQ54pe'
        'Qy(-ECY;46NpzoOzq^XLHd!t0$zHhB0G?)Z>8mdQwJ|SK2>~P7`OFe9NEmiMV*Nr!=3=+mTF}=7>}TTm1`;q+1RL9z##$G_|KTLy'
        '!q}k?bj!pkzRy+NzjIlqib5%nl<#DcsXe2zW^N0Z*JX1lr(DCQDh3TD)w@lTJy3=$;PcBg#3U09_f}qhq;$ifqtSLO<RPBZ+c^h{'
        '5`jmk<1~N-0KY+7yJ#$<g~ep|;~pe}Mdt)OmWVW=#HfQnO-KX6w{NI*OWk;VB1BRSIFl@E@SO423~Ti<HnW^^UyK_JVrL*o%G{#y'
        '<EC06s5WS5ztKQThRCWV<in}JD+9I5k(+<0PKu)Xl(LMsKo8S->yX7NCBQIE{JQ7*`;x2a)n+Ve`Sb$Govy3WU7|E%;8EuCgwcWf'
        'Z*)k0)!$c!5SL7xhIxLH-_M0h>za8mhA4<W7Li@5Y8Y7*fyzdA)@WRGkeSC2m160Z!7^6Oq<lXIsfY!!y%OI^RReajP>esEG@5J_'
        'SeKAK_O#-&^%JChbEPv;Hdq|N>G>0~Kv~!GKkZs5sQg^?22Ej+nj)nkBN5+?iE(Hri%*VPKw%NH5MLCISia@kl1Wi`e$srJ&F4S#'
        '$Svcv<?lab3;dZY#4RRMv$*QsD8@EzdK{yb$MG(OgBjqpm#T`J&y_54s#?A+guf@d!4w{ydJ0GA=HjBgE|0VOCgkqlL1gAh07j~`'
        'NWgf{uoB7GqDP9+WQHNs39N!7EaEW1Wk8sQw8Oy90jrYUMNJG!&P>Z_;8F;BZ@2~#eusirPZex%U*3EFw*B>f3s{l$CR%zW<;`~3'
        '2WAP>ud1vU%~sxF3t@HUu&ox^cfk%&$*!^+10Kkrj7bg?x&-gsB}rBCYZV0N+@JD<^ISDjN)bwjc8>EoK$}B3HyM+VMD~f=C-`8o'
        'S$%2)QfM;{oge%l7wfJzS#<XLgWhx&u_$ppy%`ZSkeKD;qSe<5lOD~$Ec;2H;!C;?*@uhYWM9-+)6ws%%d6vmqkEC8QY?{Zd?e01'
        'JaY}BS;QhS1923=DOW8U>FdXxtcjT{UL>~)x<NF89(Lef6Hu1ZIS6SA#aUEGc_7*MMfM6m)woG^)Dp0xmY#gF>qG<;byf7oV@$=O'
        'COE(lB8j$<%B544tBp$F$Z>P44e9fkR#Sv8S$MuxPL}@-5&BR|qSjd(lm}CU%yf-`boexC3TaL%y8=!khJE^BUzd}BP#OrzZij%l'
        'x@DDHYHE$WMpR7RDAT8DqiN2dQ44+9sg1X+PAO6K2{}^T`Ispg!LErwf}{>86hiD61*eCdWk-JufVYrDKiIhIhreEYym%1uj%g5W'
        'KAyoHv9;{u#lyveS@!6`qmSngemj?Oj<Y|GdMAPUPUO4U*I;)`dmrU+XR(&~LlGM4l>Y9&eI~9P@*rKy{BUY`^$A+KYC=+!kUo|5'
        'Wz1O#6*GSuRmCFsWrt?lp?7xheeltQ<L7a(_?nO{>StMmwwPzPP<PBAKLm~u<TPq8Gi>DCseG+&BcxZAsBOUc*=s`z$R2TbSrbK_'
        't^jAs<=d%~fD@ZU{GkFUtLLMyrMfo-5<?=15#57~W<hD|dv-+4s$%{i#(;vMrX<BRF}>XkBl2ly`91|Wg;6IPu}HQ}oJXk2G!z=;'
        '-L9z#`6c-mwL(i1WjxA&a9T!@X21t``7`D?4*YbpjBYeZb(ns-utzTTadYXkY2}t}^AR1$c0E|0E6~$%z=+|If21Hdxpf?KaR@Hj'
        '_AN@U{^{r^e{=kVjtlLjo3eOYHg}vnFeliRT61a%6kpgPB+y5Em}R_~v=zr$tjV&p#9dd86{^9ZG%-9un-$9?&=6&<#w~}sLG=mt'
        '_F_lSkHuCmi)~uj(#yz1l&>JwATk!&mpkDE9KI4K(@06kN-RhegqD`I>c`?KRznR0KqDhpASWo}FoHRTg(84+f>FA$YQLgG=}t(r'
        'eW6*Om^F^r-0M^lnxoc^;3`9U(g9gnc@=yQ<o-6r5P9^8g3zbwzKHe#9t6fiKtdO)`3&-H=>tVW%l4FIBfj(y<W8udvN1GAi9h;i'
        'K`3Y(0G2OcTg4g?LQokv=+r$PNADFVwS^V1qO;PEWNt)0{(5fc?~%Cg`tBIUOPT{sev~XGrT~F{?*j}23O5L6VF{LQXu|%9iVO|I'
        'AM8TN71~Oy6ts&FO)FX)P4$ouNi+@7<wHN#{EciF-i8RDRTNlQ3?`TQqJbgLV7M4!%M1%+&g=3Zm2N*x(Ac0&Ep5Y-V<FzHZ2JgG'
        '1=vLRixs9a{}}<K3^mTuS0lfK0_ia^OLfd&wEJ-ecsYtBYO4o1C~Aob(K?FIJ|HO!ZxQODdQHqTP$NpCT}3eQh^bCCBwDh2Q(yZC'
        '&do~2y$M%~&mJXTD9)N?Q>bLSt*kHxgigm+fjW5b^QvbZe1FB@vS<SH2APWLwfH2|x@-#6UK?Z*sC~+en)JHchU91wAA_AL#2-*F'
        'h0Z?4+Y=0U;6zrgBev393Q17)A%H?evI_FCfFAYg!W$vnjvqy3XqFsO1FYL#SF-1j1h02ZP;8bC43d$r4wk54-TGjUS?-F5N0}CY'
        'F3ngg#{pzgqqIiq%h0JBSH)J%`8x`^a7F+yhFVd`*qIfi6kWv_i4}hb(-q_GG~`9wGnD1g%zzs^$T{Uv2DDpRDp)iTqYVEnx7qwP'
        'eS&`9EMp*~uQpX(h%>`|U+rjxXi>4j$ET2C+F)=WjHL9GxY#%=c@O|KHU90KwO|1<&f+=D7RCC)32lU#!=GeCQIB+6rr?JA_h*o?'
        'SHv94zAP3ei#XiLC-~u~C!bhRhWO_!x3_Q~qw^5bamtMr%T%oA7-_(E5QJB88M`ep+srxzklT!&(wx6$K7iK64FUGu2oTirgou|4'
        '2`R1D7$dE5N~mO4TG{nlDQG+Qy2J<Am-t(3jV)D3zF2l`uSnlhv!JjFVvn#3!JKRq2s#B#h60$$*d)<y1b9$}>TxKpDy)h|t1z6V'
        'fC(h*iAusqGi8T#Y#L*Uj95)=m@ENBY0VJQd+7jZoU*D`s?s>bOhtwPo(!NUKjUcNUQ`<qrQMIO|Dd11OCyZ0tm(0hb<4FDs;M~@'
        '$yga;sZnbctm;=;3`HCfh$1yWk+xF^9dv(R?E3&8$dZ-OJNXg5qlOQbN`~C&sMF9F#AtY9B(3Z{a%iiH2Ii=4m!%owy3Rl_<wmxH'
        'rP<`(P{yFbp4~K5yTnc}vd9>ZF#^|E20>9Q2$)TLVMG)*Z}FmRzRJge6fQw=R%q61MVMS~RGXg+n{7S|Qwp5=0W|~*7{f?2wKg-T'
        'Th_a^HS}?m2V8NMJrCeh4ay?CYB<Vt%|TOH6z~9Rjd23#pg%a1kc89%#U{EO-IV<h7t*S{y6hDR4WMO69FTt?gEZ{B26798N=2t+'
        'A2ghbRq%(lxEaIpsRGf%&n<{L{cbCqTw0V!Bc)cw!b2x0K5|#!-$j^)#pa6PHjh8Klg%(51_GpevL$?V<T<PNTNBm=LuHNB3;jE2'
        '`biI?L+3<|w4%E#wTlHDm32~3JfcuhniP=0YjNCQQY-l#R8x=DdQ*U|P%P~5P@eoF%{xY`PeILzffMGXNO_b7>gKBBdGoI}|3-V#'
        'PC|_UI}IL|;Ux{x6iQ|Gcr$+#nT_g2b$_!@kdl}i!}dseSQS7lwT%D|#YBsFKN@FKC*rfBFBv-%(Xpfyi6GHBRAIsGuLI<@3x=x*'
        'j3vN6so^4mZY3^^7TB#;)U{oELl4$`JQ--1U)Wm{|L*YfV{Vx}6h^)4!MnZ_$56~~6mN^%)1uYl0@0$n>@1v3i<;QxIA>0^B9J<O'
        'Df4E#(E|_~9ZttO%se?ARFxhm5sRs6lF5EDx8^X(+xjQ0fW79M4FkSKDFV<6VdU^YG8+vdoQ4(md4&I_M+7T(*lPjOji^5&xW&*O'
        ';abVBm1)~<E4)ww!jK#Xr+VISAaLoE=_07z#^xEUR$_pSWg14i*^4)?f-g%(riq$;hA|mFwL0nZhG=Sb!J<2`-_+?r=n%=$wa`k;'
        '__qimA<BJGYDj6UkYa0<v)6qr`_#$~Se2_?dD4i*IF~<c@P0P#!!7F46(7-pvps0q04!K*2naYM%$Gz1WCG>kO*@xUNXgL-$h1^s'
        'McbtqwlEY6WCOmKWBblUt!}GsKbG`q;1w%9Wj#fWw{&w7dl0RfBHaKX99vBh!H4}Ri@u5$p_Pz_A6Ur6gvM9w{d9qyD7$&m2m($y'
        'JKhZ`f?r!joz=zurbF`@SrGD)?23l+EPz-Tiz?!nb+IE#*ygQj_`GREZCD2%*ezQB!>k^v!I!VzWck-(9G=PPz6Lk``MTZpZ`eOB'
        '&ral2F4}g$47cBtU%r>EUn~~c8F)^aMp#&^NbOA*5Czv&*ESn%FhUqOB;~;z4P(@V0JBE!;J?@p7FmqKX#P0Vkch&-(Q4F#zC+Q;'
        'HV`@#yKQX88B*(V_|U7%#tNIqx59xCvWuF)g1*`>?FN==FJE7@?;y#q+J2bF9!3UdU$6zi__hiWt8qrGglsC!xs5t2Qh)}Q#3DoR'
        '<{IQEQ^bo(HXIv^khI<?j7u7O)#!1mOI9QXvh2g0fQlH|m3gp)Ocgv`Vs)%Yb^y$4>&I2ndQDpj20$Rv*E=0!-eeCSJbL^f`{ggQ'
        'AaUfui1h<1OMe*}eI)%1Kj;&WlmY4QuFB>h=q*2b{^+?#Ir0D}q7GcF@K^66afZe>%q%)%q{e}goXpra4+#(XRWk<$+FFf_TW6)E'
        'i!_N+(MZ?tWis0HCH82sTDefGXP-XPg4hDZYAJtD%N)i1kD<>=5j49MK>_P=$mr{GxnHv94&<}RO;EEQwQ8{FiiwO-(K78(Fm|uF'
        '(4y@k<kF#O?Ok-jjA7J5T})a94#F+HHF5|7+Il$33F;AzPL#T|YwdN|DiNa8tS`|dExa?ZEBnXUU|bQqvV~dJdwm{Yp*SDZ2y#^+'
        'PoSr7l9ZO91%pC(<H(AwqAg;4aNa!pc=6%lBUwex_L^MFNo-j0L$6utT!>`1oy*JTijwT`)tJ_O^xI<<5P`pBao>UP0gQ_!-l}Kw'
        '=U;#E;;ZMUfURSddo3=pzCvUdB)U}zXvwJ_EW`zyps+$Mz~Mnt@Ij(Yfb%;oAC;$kDi5Z95$I;p&`D<fDtL=CeSC7ZS~YfCU6Eo!'
        'FbH)=gq4{3!Cc-Ud={P|)z0Vo+x~YC^Q4hYXm}a%1<J@Kv1iPsQRauPV&Jo`L~bH8*$!~6bpavwq5LGie4+fe7|;@P%o#87f_9}K'
        '!YHSOLa@sLe+C8}Sgty@pTvR1u)Q8kO_^f7Hn9>ABM&<$ob$#S1rE`-FgMxk+z=nK2BM`V+*T%Dqv>XCZ>{1s=-TZqRT|sDVF#;q'
        'G%aLj7TQa;ycR0I)XuW=L>nyR(|qCy(`#br$OJ^{b|wCkoha?8M9_*E0@9vyC9@Eq<Y8Ub?FD*tsOp`oq8(fK$x`jKY}wIzN{p;%'
        'PuRZo*8NAx$5;<P>SwXT$+%6W*cM$HgByZMvmp6h`@l4LGKFLhp2ebHxXxwJEwPDESI(o%;;hQmZG%wb{!f($)Q(Krx3E}(qn~Ey'
        '_e7~N=P)Osp5My@JjklE#}Kzz83gR=9`rG<!fu8(iAYhQ8>TvkiYO;m5bs^hERu(U1Q;V$fgeBxwyv@70$!<L8?o%L0Tvd@=W`DD'
        'I~iY?Z;r+2403ye#>;}?8z(RgUbRFpwKJ`x4a3LY#|8}Ph5%0p!-WdWRaIOztx6d!NS6&gr@I+*XKE10gl$_zhH>Y#wHAx4<2+F-'
        'H$9j9oS~GM^B)2VpY;{#9_rpj@fd2E05ppP!VXXgMT}Cdz0e*gMtw*6A5?0@a^tj1(0Bs5HT$EdnULbc#m65m9zZ+ZmgZs{ZEvZ-'
        '^Cq=?YH=k^39CFBjf5lmvvcd*b&?~&VG7_l3t(nFHuR)mvXJ=z_HaR}sTn=FBqGROO1HReVeXeOLEsCcQtMt<=&Irw^dYrs>}>_*'
        'ff0h&tgSurbzQvOTTf~ocPu&pJ<2-veFj8GGr{4EC#j{scor|>cor%=%JJ!|<_moG4L-_`pNy@JbsjLb@jV9IHA8AI4`YG1PJjU%'
        'LPh1<C<Syk4(+7LagM~G`~7*<A%u%#R49)@`)<wmyg7(d9@30>(Uzakcq*`e7Q(Tkw3_tPNeT82f-_nCzh7j}-+WcUy9(bc3hY!f'
        'QW=o~1G=+}zd$0*zUBxhczr`#Nq<AqnEc-_(6webN&2$sX^mqZhRE>DVGK*otZlm|V@AIz2Sp()HTw9z2p0y!vSYX}ivbypqKuEK'
        'aX!vF7^sIXR<avrKZYj~3Xo5u^OvXle+v96Bj0n@3fUoK*A<f12&g?74OBgl^ykE6@K93Bo_43y?tcx<zA?0(_S>}9Lc<kvdzC`5'
        'HJdakM9Y^I<7daGnxKaakb_NzIx>tZ_1-C0HnSPcMk<-{@Pp(q2va<p*{!WTp88kxRIH&CTRRrpYK4wgD;6>weUd%O#LnoCV@?c^'
        'zgRVXluxm#2TNjc0?%9x^=-Xl?Uxue2ok&%=Srhs&#pu{R=bTFs{q-fT)`~=-!1Li{5Yn64{)9qVmngU?-3?<d>U|j2NPm%m}H+h'
        'wSe1>U9>_I-E^a5=ez1%jQA(wa@^&Uz*j0Vv{6cp7;kiFVsgf$3e6qj+*0X+zV5MAda!BW&4*Z$!PmZhVQma1fU;iwr(1ql9^VEC'
        '_`l6fi<eM@UL2u_R0aFlYhCm$FhuC5Fu6?va143@ilU};3z4@MioZB-CK3FqiO@gJpEdm2(x5Bjod$;O;SZ3Mo{dm>xc@3)HAk=a'
        '3q+)ib*_up!mx}KTLOvmo<&Sd34?}@_R3sUWNuAx4m-Tb&_M^i8PR`Z7wF_e+)h$h=eV&&&pft%FY42Snv_7w=;LLbE&^6=u!KB)'
        '$^MS6j8iyYb|;!I>FB}UDSd?EVe6lyz2>vfYTi(F=z>>I`}IbwW}tU2vMy6tq=n<dR-oKi7WI$sMJ4_?VDa1FV@%s_4l#q9c9{)L'
        '20~u{iB)1*5F5ylaj`4HgOZ8IjT(`cNvdvy5$eq(p(nIr+;?@92Lxm*XtKRE#c*RudVR;tAQv=Y&zlkVXy2bkl<U}3GGk9k_WnXL'
        'P21&NQ@6Ag(dL7)AF*p1FoT5b-%g;p)_WLfn1VKMSXG=m%JHGO7TF(&-XI$?1f6<VK;s7~eQW-`R;{T|D2`0cd`zftw+4z#0~j0t'
        '@+g2MZPZO{w54@${96P6J+lmu`!!q6SrzQ9Y0R`)$~B|Vhv&jN5_VK%rpS<#!HtcL$(N;B>Q*ZuL~(DH-Rp0v^?>V^{4x{2%)~D<'
        '@yks7G84bd#4j`P%S`+-6Ti&FFEjDWO#Ctvzs$rhGx5tz{4x{2%)~D<@yks7G84bd#4j`P%S`+-6Ti&FFEjDWO#Ctvzs$rhGx5tz'
        '{4x{2%)~D<@yks7G84bd#4j`P%S`+-6Ti&FFEjDWO#Ctvzs$rhGx5tz{4x{2%)~D<@yks7G84bd#4j`P%S`+-6Ti&FFEjDWO#Ctv'
        'zs$rhGx5tz{4x{2%)~D<@yks7G84bd<fkt)i5(RIVAHln>=hT%BnA!+-G-w1JvuY_;vFC^c$iOBmxy@d1!^UYWsz;fEsjsyJ7a6H'
        'r!;h7H&Da(!c9xX2VNKiau!R|i8Bagf=X_v9?<$s)Mv}jH}-&ayR%Nav(z6u?3(ruSWenQlIxRS$7!E81V?`G^*(#L-F`4`fc;iq'
        'rX5gq67jbpeM@L+C86_s0h#@~>eZX<O(lAaJ(&P9`CWB(1>@u4$LIGZ-SnTmu(o~OF0?Vy`&X82KY#Rbt{v*~YKzD76ZxZn$RFR^'
        'XX=r%PMN8uv8=xja}W{#?dLB(hgx7KIy9L&x~@czyj!weX|-7nwSq;h#dDwKf7|k^)$cwLreA%EUc`!O<GZHCUs=v=m`r_UMFnx1'
        'gw)XkL|%B;RN@l`!z`)HwBp~;D3YJ+Nq;FP`DpR@qs8Ocf=>l8E7E1-TLU~HyR+GC!b4Wpa%vCfynZERp#=^K8K$~L_MF?KJh<D;'
        't=`;vg=nAYv4;`qag1PyKZ~}w2K={ooHt;qq!l5P!pyW!rtxG9a#Jn_r@f!@G2zX8D0^17v7Uv5&LvxXejH58fr{(4LI>?)oSD^U'
        '(g{vYt61buoprcfF=RL1_A-xcP-L((Rp!<JFz1%p8E9T*7s|QE>uj`uW5o*JFqEhTppV|5Usqbp&BE`n_hnP46*Eo-Ep6H4E6++{'
        'G!_qqwxgptIn(Sd3o>a;fg?JxZdRWcLvbeboyT&%<RLalBv&Rr#l#{Aw{@f%Ni!I<Dx*(&)$;I=-$UgCUp;4$Fu_#jWCXuL<*_z)'
        '!z)tn&_q99WLL+G&HGa?FHVO+Tk9&Ndu2(R3@x#jJ2@<|SQdHWrXdsoFsvr;6Elu3#1L}WxixP5jDRiO#sJ<5Vf-I4mk&%UR17aQ'
        '%fHBuc%PCnc~YWcX|X(!=-SO1l&c)^=+|kY>(Or)$9Lq1^sc24L(Y5l)W{>V!=*jdLUG|;c3w)FqtxvsRNJMJf&m?3Jp=;eu?jTl'
        '0$zxs0oeNMr?3C;{F@gqzx@7>&tJcJ@#>{QR-S$P`t|dd-+X`e`qke*fA&rM(u|R7MY*ZdA{uj{LEbw?i@nvDJWXzq(suE>X|Od>'
        '%c;I>%dX2g^Or;b^eQ-~*~htE#{eKpZjHXRYEBtPF#xnvr$bS)M1%<9WgGM|Sq2~+i<sWK0q2eS(-tBafu%BNY!Jd#&70lk0x9)D'
        '_~v#$>^pL)4<9ZbQH0p}vk;`b6cI&vDpS<Gw0?}b0f=Y|xfXXe!~P=X`YhovwnP^B#R3!rTA+oFrrgM8*eOfS=Q5p2B=-V1Iy68m'
        '#;(lP>OA%gwwpvIBi_O0^Lf?GHK4S}Lj*J0Z7^n41mol^L;g2UGT!YHd-AIE3zxHv_z6U#t4>^oYj%kW2~spp(1!j4S_>XEE${kK'
        '5X8wzmd<3Z7A-rskJfCG^3i^j$JiG@Fs8jHv_cRhzDNg+R1K$qD(MNbQ`Xv2PVff3rnJG$qzUJ2Wb|SP`L%@gC|V1+g!_mIR4IRQ'
        '_L>s9f+`CTDBP>T<Pb9HB6PQiCk$h~jd#1XWS-8|o7{Sn+n;Nb+rOgAtscz1)9f$zt{(vC!#_dT^B;pBXk*;Z4)OcuWQ;%>g`*oM'
        'vwnjk&>7bfLSBK$=gZaUc#KnIg@#)-r#ia>o{@YPFW_Jt@B%?GR%*hoY!}+fgHkqJi8GRwPEixc){udk#V{czZg;)%YD9R5D`SFq'
        '#EFbZ929<s9u@5cqGagg!^|P8y-5%#roPqMgSFY{oV8@=-O9-L)g)-P$UY}QT8}QkJ;a3j`<=`YRz~3ehY+?2T1pXdU=i(ov$}@V'
        'TN%bXZhcZcK&Pujor>k~?y!y#LRW)JUZEwY(UsHBL({m3K@1(>FhEk&MAV8L;gOKFP=}c=0T*W#f-&;=Bukp`Me987U5q;u*Cm@?'
        '(8t}gAIW(G_wLQ_pK2M`hZpPB!}WvQ@Iasyqt&=af!V7;i%+KCYjBizyiw995zMSIOSiRc4$*7cMJHfuEZ18S25(`_8W&fv8L-7z'
        'EEQA?<Nd3U0#LRhcCZPDNHD{Dn(VrNKhUcoLxG#wkNl%iOc*Zo?{Q<}h1OA_(T9R~^cK@q8~R`U&|at`!v$CszRbF)cNA*I3gfrt'
        'Icq;&t8c<xNNUc-=m~pjTq_yI1)W;*w;b`qp+0JD35|Yw_faU^4+YHCHt@%za8K3rqApDXM(qoaQEy$)dxq3G+4o~L1PN(dHH}*9'
        '6fa$M$p*N3c-vx+5E6xSxKd<nM9t6(ZvrfJ>Jx>f9i(&(%*B2enlWg<pK=w8$WL+K?g;V8AvC`?p(z%(c9o9h0CA2nJdLQW_&hL>'
        'EpEi9K{>Ej^>n_rbZk4G)xA4!G-s$mxHgtx3}MRg?l4AHk~^ngwqyOg?K6Hqc8jf=&;r&t{7I%_Lc7DZDj3QvnZS6zSuvj7Jl<n*'
        '_Zf-nm*#l;x8vn$?2<9A+o00&`L5#=`n`=7T8AVpWJR)dY`VN-LIGhW8T^=I8A*O<)z*MyOvVfF5lU~9I@*<qLL}PXSGSHQ#GJ#v'
        'F%Dc4s-kcftsiKXT4ckXD-5&_#b&Dw%7wnI^6*eBB2@W!_0exWTz*7<=)uRQ4}N|6@T2V8Z=Nv|_w+VR-M|0QW88eRgMNVK>h9mq'
        'j&M33K6v!_@y8#1^wERg&SIKd#(VJa^zkDMISZ%2^xTBJb)SyIO@Il_ZgKXdwi2~_)QoWR)o*|O(QhCARt3LF4-Wls`O)JCj~?dP'
        'uSV@LRTCr82gy#}V9Q8dxZQ&qSN-r|Ty-c!EQWOHAAR`v@uOe=db0F~AD+r{vh?G0O^SF8q@-(EKPbxeZ_3G9lEeAc9rI5TNpD)='
        'x5}CaucF{PO{5&&awYq4*|MfCc|X}>Kt@)mc0Al@o1q){AwfqV;YhO37@)-cO|eHW7P!gmxz1>`H6)9c!Knq)&c~Vb2eYk<KciW5'
        '5O_L?JNU``aj?@MLg7-wXXC&ILZo33z$Ydy!aDkd)Y6BzCPV%xvFij7|6nV6>$yBNnPc_;XSY-#8k;FjWePc-9Vo_e8)ByaKrv?7'
        'ZPf_GKFU!l^*B!cB1<j1zn=UB|NQF-I8Hun{wg%|zy7y8hj)Ch*4y{}RS~k|)}<?SPYbUP2LUZ56Ekni1SG57tvRB0U*c1GF_k72'
        'c^BYFL!n=l>dd74Dk-kg)0UUvu`-zG>k(BSFB1$c#DwCeFdv1}g!>x<#;7zCH<Uz)?@fPJi<8d2{U$s4@hv==JkL@hP0mdY;MI38'
        'pT9nN{rv2eJ^6C_TsHrQOkS2Bqgm)ydxWt_kEc)Tw;+5(%O6Aa59Apom^Nh20d%_(v#<JdnFkIrS~(z+aE4FMUT8CK=Gz00S}knC'
        'rVQ8I6lzNu=+BI#yKMET(Cl}(g#gCkD}ziOI3KnNV>zF$JHWQWOjJ`{5KAdO1K$~J1M?76q$YW_=(Ui9nJp1P9TfFr^{p%+m0PpT'
        'Jn3#8D=T{PX=;@}37A7O<*k%go7EYz9ejTc>z>-1btq-hjh@@B=DMP{n$nzx4I!(=dTb!_Mkj}>+VX8TXC;PW@HB0AsY9uWF4nvV'
        '^6RqJ`kiWhn*E)k6yaVRSq&TrNL257mVIy#_n&`otP$v#SYn_`)v`&~KFNicDl4mN>rThsgyC}6T%!V~BQRo?Z1HJma+*(010QC*'
        'AhS2fV=Qu6WU*?B@-qe^?6^-SGS%h~Zk5oT%d<CscyV_2{PQg6Kh__9_5A5e!ydg%&l9^|t*4uz2Oc(KrVU`ix-E2iyRs+TI+9sn'
        '2jM=bg!}i6R+3U*^Z4{d<OvIeATE8Sx2h&Fr5kHv8N)c_V^qtUB@+GXPzRJ-YvaY2FTVNxx1W9g&8t5=f0<`T+A}Jiv#czvy0-$k'
        'V}*=a0}0yfhdyh#0;C^{uoRyJwu<(<<<g#Rx7JmFJtY^JUe3&>d|4KY#}9mO>tAQBB6}i@c3Vme)a;H|%VK6){t>+Rw4q%P2Oll6'
        '-^;OyOOf2K+$(C&j#gh_8j4JgXKfMDfZ<t%K8i8+asNI{2fY>^yU)b0-m@o0=l%O6e|<r1;C%G8#dV+g7f)Y&_3i8D2e95C)Zcvj'
        '?Ah}-Z}NC+lwFO4v16~{5Hql@&9BVwoY{3i)V8Zr4VWn@v3@c;$?Tp@n2q5g-W%M{aTPbK-bX%CCeqAqI!WP*$qnSP-yf^hl;%5#'
        'cWTFb<i`-@B)c-ACFRFS9aSu!3im-}xuxK~*J$D?0@<2FV%;0#f0LUnV|7tzov6wv*_H!B=iM&cV_w-C0nb|5IAZ1dVTT(-wOOiW'
        '?+dk=6)?~9QC%`M4#bq#7$UD|KAss1hwaGd7NK7!b;ZL7NxapjC2`fyn@6!xBBfkWb)o0UdGjG-Dw<hH9<Mfbl>@x;C`^>rRIVwm'
        '=UWyLFasFeSz29sQOk814!J{?Aa>S`d=mE;WpL;Bet@8f`M0yz=l4(w!yQTMPs1>*ybmR(+9+(Jt$NFGO4`o#vPFwhwd>h34Xr~V'
        'wONUcN>01|BXltp(%2LY3w`Ud9OgH`Xk4}Ed-_d#d0AWKSlsUQ+H^ZBAN8JL-enW6mlC7v36i`@!jt+x@NHQU18(f{KXw(7McO;J'
        ')p7|9wnmKHtsWH2YkorO^;4@72%RZRO38fq*Bi)%H+na;Ds0N&*OW*cc{FIJ1D*s-;0cK9B&}8bv8U7&mTBH;4D&i;rSxFZ51L>I'
        '3{$IVMMNI6BG(TVk319NnGnx}cqYU%A)X2GOo(SfJQL!X5YL2oCd4x#o(b_xh-X4P6XKZ=&xCj;#4{nD3GqybXF~qVW<oynOo(Sf'
        'JQL!X5YL2oCd4x#o(b_xh-X4P6XKZ=&xCj;#4{nD3GqybXF@y^;+YW7gm@;zGa;S{`LCA=nPr;&xYg=yj$LY-nEZJ2-fnVgrGaOE'
        'vcX=`J1%MR7UDOWP0`MMX=^#V|K+L-H=^kkDL>U@?!0+_m$_TL<SOmLeXH?Yul>-&l_k}N*Z=WSq}X>*%uOgw?bx=*r?)R&nuTkZ'
        'W_Dd1x@We$pO-PaqMl!flwt^?7>d~1Enc?}UG32K*4l)s7t+>dH@yE=CfpJg49SD$gt6<OUTZ^3%o-BD?*=OJczOj@mfS!!_9PrH'
        'qq5C<t&<7ci%-qXFJw9@>x$$cX4+n~+vp@1AmuffjRlc$X&7Y!J7S+V@@{LiKffqO#m#ZFXKjNhu{c75_Wjc)mwEwDv(ogMuC3xV'
        'r4-l`atv`?n@4(eL+JhZn%TDGqj^a6jV&aD7)t0KeW$Bl+nzT+Lh*W&NX5?jsw~--)%xqn76ev|Jt3)a^m?bzy|?U=E`w|dnf>F_'
        'FQ32s<_$YQE*2;8U)IPq`{a|eubzJM#jDp}fB)sTFFt?z^4arGKmAcD0=w&nK1h*YWG``n^bfcIkgYZ6+}N=ncW;;S9qwq{bLQ@1'
        'W6rphQQC|*<0LX<AN_d}Nk$r3h6Jcm3)xP?0^$CYKHdO^j?KevJGoOZUN&X{mxA{+RLfmmba8^n+s(pB&%{g>Q*TBh9lKbb+I1M#'
        'hB0ZAtT%r%v!>qdLQ{|=mC3byW*S4?*TtUqB-wS9cIiVPc<rw}o_lOh8!q{2OvZ`gK9DfhdK=SGUM)vCI`VV4GUtHoWd=1HT>k`R'
        'FMgDo*p_xACU)gLv395bItsFf{?iiB!ThFlgl_5A75cdT3<;?&cC_xxfxVu8lA0pc<KcfS*5d%i!Oi@e;2$Z(BLl)i_T~`cVK0v;'
        '4{GmbGQWr&_$h#geR1CW?EsG#Nuy$GX|5^!D*98&W``L6fkQa6JB1O`c=5R<P&E9!ZRK$HvGYA+C>OXtPt=~JU=F!`VE^l2c6=5h'
        '8ucE;*)|h@qdSPK;-P2J>?m&q%EntBC->~m#?Q4qasVNi^%`9IXD@Jff|;xqDYGmIJMPlU;}KVEy)HsC%8K+NKfNAY!81+3UW6Tx'
        '{Y~y~4Thhd2=;%L`0oc->&63MIz!t|hs$LRrGs_r0fLs*zYog`xfcqO5ZKjh>-0s7I{-BdaESqUB~Q&U*_Fk&HZb&7!P}j53jUx^'
        '!eO(Bx3FlPu;V05m!_Q1dmXeCZ)HzO=vw3&ZIk@<^RJ#iee?YLGyTuAuU?=f|BKIay(vYbfwzA4^z7{WKRo}R`4bDdC|js+YUw`Q'
        'LB=-4Gu$06J6?$@DB1a4?*f|avt`SIh)gc4hJ#({ZDjQ0hj7t3Zn!u3-JkLniCi0S+jhqIA-SD5T34DcI5-z#H~LgWAjXp<3}xHJ'
        'j#kQ;N5TkR)FLtThj4%29q~;7J4Tt6TtQ6Rzqc$VuZRj4h;|WfRm9s2LXb1E-mPoHyK)Sfw~DUN7><L-96aXWF$a%1c+A0L4jyyx'
        'n1jb0Jm%mr2ah>;%)w(09&_-RgU1{^_WwC}?5Sa@6lsOD6QsGN$vJNxJ@#>giKXb2|2T|TjC4%Q)t|B~(g2z+?a!83;Z66za1qUw'
        'hBKqc8AQA9#IgXbk2f=Kf{h*S^Hfw847gQwU9A9v2#euOc#uFkPgq9Su<T-wqtPVZZQvdlw`n)+uGeb|xz(BJX}!%^g`*`$WPWA6'
        'Mhc-Ux;|)a8t+X1kP<sH-#4(QE7H)4WY0UjM^Dd8Hrzh1)S>V@3p2!X47+KCxla+sv+w41VdW|tF)YdIg5w|pEx_+mPyBYiLLGr7'
        '-aig5(76VGf=<d4BJ?zrVYv^43hF4jEQ1x8wtPp_iC9~N?-9}=92!t(gJsl0SkZ)=@yf=0m6?%Zgan$~!mZ|SWpuH7bk^m2uz^pM'
        'AVnYw4OvomV1{UpM3>zREq2UwhyJ!?&LRXewyc}BRBv1F21^<g^$kOFVgL)jAEdo_A2&Dx!Xr6Pr93-JV)YPHwH+k~EL%oO3cKzx'
        'gflH!5Y&piNo-X){QoqVy=@ot)_ccxY@cKM9NXvEKF9Vsw(s8y+xG>t2Ag8}>P^@-D{X-9meUbgmDd_AoDk5YM+)#0JNPhSSJYu+'
        '%rK*lhZRu0GhK3B*6o&He_M=s@4LD}ENI?j4<9^w{2=?~FLNZ3l62OU3_rTZMQR$z`SWXv1G{~mD?xBvetX@bJmWhQuWW^vv;6tj'
        'U%dEAoUPyjnk%9&0eXn}Fo+)rM@?S$d-?AMxPP3a>|g|z1sbHxgUt>m5W}vU*VVdQ?w55L0Bx{?=jFR{skYFl`lc6er?+S)8}E=z'
        'hh#b=^WOx?eEc8Xe#;@54#{*#rb99vlIf64hh#b=(;=A-$#h7jLoywb>5xo^WI80%A(;-zbV#N{G98lXkj$SCB=Z;9n<Vxf8-z8*'
        'CU_5BxzkWb+>VgD9QQ}#L(R1;hA%mIB0K7LvbQ2i^JS%+E05<>{?pIl{@~3-M)D(JN!u??@b|&)x^vcuU<L#tdzCQ|cWOwY^X4yj'
        'f$W?Ji@#<k*<a#Z@qztDR|gdWS7D}+pEz@&BXK))7UN(#;nQ592i%E1O9z*=6Xj_?$;(Hj{3-fmTxncrS6(7I)b&ZfzR*05yEui7'
        'ay<J;h80>q_yn<k`JFIx479F}5kd$(<R<Bl@i&;BP3d-@Jo3VZ{RkNkR;*tBqZ^#dt4NcFVFGORs;Hq0u$eqaaPDM(97XIXVn-1>'
        'ir7)ajv{sxv7?9`MeHbIM-e-U*ipoeB6bw9qlg_v{9hhL{E?%G9YyRYVn-1>ir7)ajv{sxv7?9`MeHbIM-e-U*ipoeB6bw9qlg_v'
        '>?mSK5j%?5QN)fSb`-Irh#f`jC}KwuJBrv*#Ev3%6tSa-9YyRYVn-1>ir7)ajv{sxv7?9`MeHczpB;+$p`(Z$MeHbIM-e-U*ipoe'
        'B6bw9qlg_v>?mSK5j%?5QN)fSb`-Irh#f`jC}KwuJBrv*#Ev3%6tSa-9YyRYVn-1>ir7)ajv{sxv7?9`MeHbIM-e-U*ipoeB6bw9'
        'qlg_v>?q=&8H)Ikqlg_v>?mSK5j%?5QN)fSb`-Irh#f`jC}KwuJBrv*#Ev3%6tSa-9YyRYVn-1>ir7)ajv{sxv7?9`MeHbIM-e-U'
        '*ipoeB6bw9qlg_v>?mSK5j%?5QN)fSb`-Irh#f`jDB_<PiuglE5j%?5QN)fSb`-Irh#f`jC}KwuJBrv*#Ev3%6tSa-9YyRYVn-1>'
        'ir7)ajv{sxv7?9`MeHbIM-e-U*ipoeB6bw9qlg_v>?mSK5j%?5QN)fSb`-Irh#f`jC}KwuJBrv*#6L3>@nc63JBrv*#Ev3%6tSa-'
        '9YyRYVn-1>ir7)ajv{sxv7?9`MeHbIM-e-U*ipoeB6bw9qlg_v>?mSK5j%?5QN)fSb`-Irh#f`jC}KwuJBrv*#Ev3%6tSa-9YyRY'
        'Vn-1>ir7)aKQk2ZM~)(P6tSa-9YyRYVn-1>ir7)ajv{sxv7?9`MeHbIM-e-U*ipoeB6bw9qlg_v>?mSK5j%?5QN)fSb`-Irh#f`j'
        'C}KwuJBrv*#Ev3%6tSa-9YyRYVn-1>ir7)ajv{sxv7?B8J}6>^J)Fo%oz$YU=E9IgGmk7b-xS^3l^Dm4Gj^P@<BT0=>^Nh`89UC{'
        'amJ1_cAT-}j2&m}IAg~dJI>f~#*Q;~oU!AK9cSz~W5*dg&e(Cr|Nb~*B}2y=JJ#5-#*Q_1tg&N_9c%1ZW5*gh*4VMejx~0yv15%L'
        'YwTEK#~M4<*s;d{39-h1{p<e&DkTLs'
    ).encode("ascii")
)))
# PR #53's docs were captured from its since-deleted branch; they shipped
# unchanged in v0.6.0, so the fixture history tags them as that release.
_LEGACY_FIXTURES["sources"]["v0.6.0"] = _LEGACY_FIXTURES["sources"].pop(
    "origin/fix/lint-clean-generated-markdown"
)


def _render(repo_type="python", name="sample", screenshots=False, actions_minutes_rules=True):
    return bootstrap.generate_files(
        {"name": name, "repo_type": repo_type, "postgres": False, "scheme": "App",
         "screenshots": screenshots, "actions_minutes_rules": actions_minutes_rules}
    )


def _keeping_block(agents: str, original: str) -> str:
    """The rendered AGENTS.md with `original`'s `next dev` block, which --adopt keeps."""
    return agents.replace(
        bootstrap._nextjs_rules_block(agents), bootstrap._nextjs_rules_block(original), 1
    )


def _git(repo: Path, *args):
    subprocess.run(
        ["git", "-C", str(repo), *args],
        check=True,
        capture_output=True,
        env={"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.com",
             "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.com",
             "PATH": os.environ.get("PATH", os.defpath)},
    )


def _skip_without_tags(test, detail=""):
    """Skip a test that reads this checkout's release tags when there are none,
    except in GitHub Actions: validate.yml fetches every tag, so a missing
    one there is a failure, not a quiet skip. detail says what went wrong."""
    detail = f" ({detail.strip()})" if detail.strip() else ""
    if os.environ.get("GITHUB_ACTIONS") == "true":
        test.fail(
            f"release tags unavailable{detail}; validate.yml checks out with fetch-depth: 0 to have them, "
            "and a fork's own run needs this repository's tags pushed to it"
        )
    test.skipTest(f"release tags unavailable{detail}")


class ExistingRepositoryTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.repo = Path(self._tmp.name) / "sample"
        self.repo.mkdir()

    def tearDown(self):
        self._tmp.cleanup()

    def _git_init(self):
        _git(self.repo, "init", "-q")

    def _commit_all(self):
        _git(self.repo, "init", "-q")
        _git(self.repo, "add", "-A")
        _git(self.repo, "commit", "-q", "-m", "init")

    def _write(self, rel, text):
        path = self.repo / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)

    def _agents_missing_a_section(self, files):
        """A lossless-to-rebuild AGENTS.md: the template minus one generated section."""
        generated, owned = bootstrap._split_project_specifics(files["AGENTS.md"])
        start = generated.index("## Preservation and destructive operations")
        end = generated.index("## Definition of done")
        return generated[:start] + generated[end:] + owned

    def _legacy_templates(self):
        """A disposable tagged history built entirely from checked-in bodies."""
        repo = Path(self._tmp.name) / "legacy"
        repo.mkdir()
        templates = repo / "templates"
        templates.mkdir()
        _git(repo, "init", "-q")
        for ref, sources in _LEGACY_FIXTURES["sources"].items():
            for path in templates.iterdir():
                path.unlink()
            for name, body in sources.items():
                (templates / name).write_text(body, encoding="utf-8")
            _git(repo, "add", "-A")
            _git(repo, "commit", "-q", "--allow-empty", "-m", ref)
            _git(repo, "tag", ref)
        return templates

    def test_check_reports_missing_files_and_never_writes(self):
        files = _render()
        report = bootstrap.compare_repository(self.repo, files)
        self.assertTrue(all(status == "missing" for status, _ in report.values()))
        self.assertEqual(list(self.repo.iterdir()), [])

    def test_adopt_into_empty_directory_then_check_is_aligned(self):
        files = _render()
        actions = bootstrap.adopt_repository(self.repo, files)
        self.assertEqual({a for a, _, _ in actions}, {"wrote"})
        report = bootstrap.compare_repository(self.repo, files)
        self.assertTrue(all(status == "same" for status, _ in report.values()), report)

    def test_adopt_keeps_existing_non_agents_files(self):
        files = _render()
        self._write("README.md", "# Mine\n")
        self._write(bootstrap.CURRENT_WORK, "# Current work\n\nOurs.\n")
        actions = bootstrap.adopt_repository(self.repo, files)
        for rel in ("README.md", bootstrap.CURRENT_WORK):
            self.assertIn(("kept", rel, "differs from the template; not overwritten"), actions)
        self.assertEqual((self.repo / "README.md").read_text(), "# Mine\n")
        self.assertEqual((self.repo / bootstrap.CURRENT_WORK).read_text(), "# Current work\n\nOurs.\n")

    def test_adopt_nextjs_readme_links_to_a_preserved_older_lint_baseline(self):
        files = _render("nextjs")
        baseline = "docs/lint-baseline.md"
        older_baseline = (
            "# Lint Baseline\n\n"
            "## Policy: the baseline is zero\n\n"
            "Cover every file the baseline verifier scans.\n"
        )
        self._write(baseline, older_baseline)
        actions = bootstrap.adopt_repository(self.repo, files)
        self.assertIn(("wrote", "README.md", ""), actions)
        self.assertIn(("kept", baseline, "differs from the template; not overwritten"), actions)
        self.assertEqual((self.repo / baseline).read_text(), older_baseline)
        self.assertIn(
            f"[lint baseline's file coverage]({baseline})",
            (self.repo / "README.md").read_text(),
        )

    def test_claude_settings_are_written_when_missing_and_judged_on_session_url_alone(self):
        files = _render()
        rel = bootstrap.CLAUDE_SETTINGS
        self.assertEqual(json.loads(files[rel]), {"attribution": {"sessionUrl": False}})
        self.assertEqual(bootstrap.compare_repository(self.repo, files)[rel], ("missing", None))
        self.assertIn(("wrote", rel, ""), bootstrap.adopt_repository(self.repo, files))
        self.assertEqual((self.repo / rel).read_text(), files[rel])
        self.assertEqual(bootstrap.compare_repository(self.repo, files)[rel], ("same", None))
        # Other keys and formatting are the repository's own: not drift.
        own = '{"permissions": {"allow": ["Bash(ls)"]},\n "attribution": {"sessionUrl": false, "pr": ""}}'
        self._write(rel, own)
        self.assertEqual(bootstrap.compare_repository(self.repo, files)[rel], ("same", None))
        self.assertNotIn(rel, [action[1] for action in bootstrap.adopt_repository(self.repo, files)])
        self.assertEqual((self.repo / rel).read_text(), own)

    def test_claude_settings_that_differ_are_reported_and_never_overwritten(self):
        files = _render()
        rel = bootstrap.CLAUDE_SETTINGS
        unset = "attribution.sessionUrl is not false"
        for text, needle in (
            ('{\n  "permissions": {"deny": []},\n  "attribution": {"sessionUrl": true}\n}\n', unset),
            ('{"permissions": {}}', unset),
            ('{"attribution": {"sessionUrl": "false"}}', unset),
            ('{"attribution": false}', unset),
            ("[]", "not a JSON object"),
            ("{\n", "not valid JSON"),
            ('{"attribution": {"sessionUrl": false}, "x": NaN}', "not valid JSON"),
            ('{"attribution": {"sessionUrl": false}, "x": -Infinity}', "not valid JSON"),
            ('{"attribution": {"sessionUrl": false}, "x": ' + "[" * 100_000 + "]" * 100_000 + "}",
             "nested too deeply"),
        ):
            with self.subTest(text=text):
                self._write(rel, text)
                status, detail = bootstrap.compare_repository(self.repo, files)[rel]
                self.assertEqual(status, "differs")
                self.assertIn(needle, detail)
                self.assertIn("attribution.sessionUrl", detail)
                self.assertIn(("kept", rel, f"{detail}; not overwritten"), bootstrap.adopt_repository(self.repo, files))
                self.assertEqual((self.repo / rel).read_text(), text)
        (self.repo / rel).write_bytes(b"\xff\xfe{}")
        self.assertEqual(bootstrap.compare_repository(self.repo, files)[rel][0], "differs")
        self.assertEqual((self.repo / rel).read_bytes(), b"\xff\xfe{}")

    def test_claude_settings_behind_a_symlink_or_ignored_are_refused(self):
        files = _render()
        rel = bootstrap.CLAUDE_SETTINGS
        self._write("elsewhere/settings.json", "{}\n")
        (self.repo / ".claude").mkdir()
        (self.repo / rel).symlink_to("../elsewhere/settings.json")
        refused = ("symlink", "a symlink in this path; not compared or written")
        self.assertEqual(bootstrap.compare_repository(self.repo, files)[rel], refused)
        self.assertIn(("refused", rel, refused[1]), bootstrap.adopt_repository(self.repo, files))
        self.assertEqual((self.repo / "elsewhere/settings.json").read_text(), "{}\n")
        (self.repo / rel).unlink()
        self._git_init()
        self._write(".gitignore", ".claude/settings.json\n")
        ignored = ("ignored", "ignored by git; update the ignore rules before adopting")
        self.assertEqual(bootstrap.compare_repository(self.repo, files)[rel], ignored)
        self.assertIn(("refused", rel, ignored[1]), bootstrap.adopt_repository(self.repo, files))
        self.assertFalse((self.repo / rel).exists())

    def test_adopt_adds_no_pull_request_template_beside_the_repository_own(self):
        files = _render()
        for own in ("pull_request_template.md", "docs/pull_request_template.md", ".github/PULL_REQUEST_TEMPLATE.md",
                    "docs/PULL_REQUEST_TEMPLATE.txt", "pull_request_template.markdown",
                    "docs/pull_request_template"):
            with self.subTest(own=own):
                shutil.rmtree(self.repo)
                self.repo.mkdir()
                self._write(own, "## Ours\n")
                detail = f"the repository's own pull request template is {own}; not added"
                self.assertEqual(bootstrap.compare_repository(self.repo, files)[bootstrap.PR_TEMPLATE], ("own", detail))
                self.assertIn(("kept", bootstrap.PR_TEMPLATE, detail), bootstrap.adopt_repository(self.repo, files))
                # By listing, since on a case-insensitive filesystem another spelling opens as it.
                self.assertFalse(bootstrap._exact_path_exists(self.repo, bootstrap.PR_TEMPLATE))
                self.assertEqual((self.repo / own).read_text(), "## Ours\n")
        # On a case-insensitive filesystem .github/PULL_REQUEST_TEMPLATE.md
        # opens as the generated path, but only its own spelling is listed.
        # A case-sensitive one is made to behave so.
        shutil.rmtree(self.repo)
        self.repo.mkdir()
        self._write(".github/PULL_REQUEST_TEMPLATE.md", "## Ours\n")
        listdir = os.listdir

        def case_insensitive_listing(path):
            hidden = Path(path) == self.repo / ".github"
            return [entry for entry in listdir(path) if not (hidden and entry == "pull_request_template.md")]

        emulated = contextlib.nullcontext()
        if not (self.repo / bootstrap.PR_TEMPLATE).exists():
            os.link(self.repo / ".github/PULL_REQUEST_TEMPLATE.md", self.repo / bootstrap.PR_TEMPLATE)
            emulated = unittest.mock.patch("os.listdir", case_insensitive_listing)
        detail = "the repository's own pull request template is .github/PULL_REQUEST_TEMPLATE.md; not added"
        with emulated:
            self.assertEqual(bootstrap.compare_repository(self.repo, files)[bootstrap.PR_TEMPLATE], ("own", detail))
        # A symlink at the generated path is the repository's own template too.
        shutil.rmtree(self.repo)
        self.repo.mkdir()
        self._write("docs/pr.md", "## Ours\n")
        (self.repo / ".github").mkdir()
        (self.repo / bootstrap.PR_TEMPLATE).symlink_to("../docs/pr.md")
        detail = "the repository's own pull request template is a symlink here; not compared or written"
        self.assertEqual(bootstrap.compare_repository(self.repo, files)[bootstrap.PR_TEMPLATE], ("own", detail))
        self.assertIn(("kept", bootstrap.PR_TEMPLATE, detail), bootstrap.adopt_repository(self.repo, files))
        self.assertEqual(os.readlink(self.repo / bootstrap.PR_TEMPLATE), "../docs/pr.md")
        # One to no file is refused, since no template reaches the default branch through it.
        refused = ("symlink", "a symlink to no file here; not compared or written")
        for target in ("../docs/missing.md", "../docs"):
            with self.subTest(target=target):
                (self.repo / bootstrap.PR_TEMPLATE).unlink()
                (self.repo / bootstrap.PR_TEMPLATE).symlink_to(target)
                self.assertEqual(bootstrap.compare_repository(self.repo, files)[bootstrap.PR_TEMPLATE], refused)
                self.assertIn(("refused", bootstrap.PR_TEMPLATE, refused[1]), bootstrap.adopt_repository(self.repo, files))
                self.assertEqual(os.readlink(self.repo / bootstrap.PR_TEMPLATE), target)
        # Ignored by git, a written template would never reach the default branch.
        shutil.rmtree(self.repo)
        self.repo.mkdir()
        self._git_init()
        self._write(".gitignore", ".github/pull_request_template.md\n")
        ignored = ("ignored", "ignored by git; update the ignore rules before adopting")
        self.assertEqual(bootstrap.compare_repository(self.repo, files)[bootstrap.PR_TEMPLATE], ignored)
        self.assertIn(("refused", bootstrap.PR_TEMPLATE, ignored[1]), bootstrap.adopt_repository(self.repo, files))
        self.assertFalse((self.repo / bootstrap.PR_TEMPLATE).exists())
        # So would an untracked file already there; a tracked one does reach it.
        self._write(bootstrap.PR_TEMPLATE, files[bootstrap.PR_TEMPLATE])
        self.assertEqual(bootstrap.compare_repository(self.repo, files)[bootstrap.PR_TEMPLATE], ignored)
        _git(self.repo, "add", "-f", bootstrap.PR_TEMPLATE)
        self.assertEqual(bootstrap.compare_repository(self.repo, files)[bootstrap.PR_TEMPLATE], ("same", None))
        # Nor does a template of the repository's own that git ignores count.
        shutil.rmtree(self.repo)
        self.repo.mkdir()
        self._git_init()
        self._write(".gitignore", "docs/pull_request_template.md\n")
        self._write("docs/pull_request_template.md", "## Local\n")
        self.assertIn(("wrote", bootstrap.PR_TEMPLATE, ""), bootstrap.adopt_repository(self.repo, files))
        # A template in any other folder, a file only named like one, or a
        # folder or dangling symlink named like a file, is not GitHub's. A
        # PULL_REQUEST_TEMPLATE folder fills a pull request only when a link
        # names one of its templates, so the default goes beside it.
        shutil.rmtree(self.repo)
        self.repo.mkdir()
        self._write("templates/pull_request_template.md", "## Not read by GitHub\n")
        self._write("docs/pull_request_template_notes.md", "Notes.\n")
        self._write("docs/pull_request_template.md/notes.md", "Notes.\n")
        (self.repo / "pull_request_template.txt").symlink_to("missing.txt")
        (self.repo / "docs/pull_request_template").symlink_to("missing")
        self._write(".github/PULL_REQUEST_TEMPLATE/bug.md", "## Bug\n")
        self._write("PULL_REQUEST_TEMPLATE/feature.md", "## Feature\n")
        self.assertIn(("wrote", bootstrap.PR_TEMPLATE, ""), bootstrap.adopt_repository(self.repo, files))
        self.assertEqual((self.repo / bootstrap.PR_TEMPLATE).read_text(), files[bootstrap.PR_TEMPLATE])
        self.assertEqual((self.repo / ".github/PULL_REQUEST_TEMPLATE/bug.md").read_text(), "## Bug\n")
        # The template itself is the repository's once written.
        self._write(bootstrap.PR_TEMPLATE, "## Ours\n")
        self.assertIn(("kept", bootstrap.PR_TEMPLATE, "differs from the template; not overwritten"),
                      bootstrap.adopt_repository(self.repo, files))

    def test_adopt_rebuilds_agents_keeping_project_specifics(self):
        files = _render()
        agents = files["AGENTS.md"]
        mine = "## Project specifics\n\n- Never touch the billing module.\n\n## Local notes\n\nKeep.\n"
        generated = bootstrap._split_project_specifics(agents)[0]
        # A generated section the repository lacks, plus a repository-owned
        # tail: rebuilding is lossless, so no opt-in is needed.
        start = generated.index("## Preservation and destructive operations")
        end = generated.index("## Definition of done")
        self._write("AGENTS.md", generated[:start] + generated[end:] + mine)
        rows = bootstrap.compare_agents(agents, (self.repo / "AGENTS.md").read_text())
        self.assertIn(("missing", "## Preservation and destructive operations"), rows)
        self._commit_all()
        actions = bootstrap.adopt_repository(self.repo, files)
        self.assertNotIn("refused", {a for a, _, _ in actions}, actions)
        result = (self.repo / "AGENTS.md").read_text()
        self.assertTrue(result.endswith(mine))
        self.assertEqual(bootstrap._split_project_specifics(result)[0], generated)

    def test_adopt_upgrades_a_0_11_hub(self):
        # The 0.11 hub carried two sections that are now Definition of done
        # bullets, and opened `## Project specifics` with template guidance
        # that now sits above it. Rebuilding drops all three and keeps the
        # repository's own rules.
        files = _render()
        generated = bootstrap._split_project_specifics(files["AGENTS.md"])[0]
        skills = generated.index("## Skills")
        old_sections = (
            "## Fresh-eyes review\n\nA different agent or reviewer must review substantial work.\n\n"
            "## Recall is not evidence\n\nCheck capability claims against a primary source.\n\n"
        )
        mine = "### Stop and ask\n\n- Ask before touching billing.\n"
        original = (generated[:skills] + old_sections + generated[skills:]
                    + "## Project specifics\n\n" + _GUIDANCE_0_6 + "\n" + mine)
        self._write("AGENTS.md", original)
        self._commit_all()
        rows = bootstrap.compare_agents(files["AGENTS.md"], original)
        for heading in ("## Fresh-eyes review", "## Recall is not evidence",
                        bootstrap.RETIRED_SPECIFICS_GUIDANCE):
            self.assertIn(("retired", heading), rows)
        self.assertFalse([heading for status, heading in rows if status == "local"], rows)
        actions = bootstrap.adopt_repository(self.repo, files)
        self.assertEqual(next(a for a in actions if a[1] == "AGENTS.md")[0], "refused")
        self.assertEqual((self.repo / "AGENTS.md").read_text(), original)
        actions = bootstrap.adopt_repository(self.repo, files, True)
        self.assertEqual(next(a for a in actions if a[1] == "AGENTS.md")[0], "updated")
        result = (self.repo / "AGENTS.md").read_text()
        self.assertEqual(result, generated + "## Project specifics\n\n" + mine)
        self.assertEqual(bootstrap.compare_repository(self.repo, files)["AGENTS.md"][0], "same")

    def test_adopt_upgrades_the_real_0_11_1_nextjs_hub(self):
        files = bootstrap.generate_files({"name": "sample", "repo_type": "nextjs", "postgres": False})
        mine = "### Stop and ask\n\n- Ask before touching billing.\n"
        original = _AGENTS_0_11_1_NEXTJS + "\n" + mine
        self.assertIn("## Fresh-eyes review", original)
        self._write("AGENTS.md", original)
        self._commit_all()
        rows = bootstrap.compare_agents(files["AGENTS.md"], original)
        self.assertFalse([heading for status, heading in rows if status == "local"], rows)
        self.assertEqual(
            sorted(heading for status, heading in rows if status == "retired"),
            sorted(["## Fresh-eyes review", "## Recall is not evidence",
                    bootstrap.RETIRED_SPECIFICS_GUIDANCE]),
        )
        actions = bootstrap.adopt_repository(self.repo, files, True)
        self.assertEqual(next(a for a in actions if a[1] == "AGENTS.md")[0], "updated")
        result = (self.repo / "AGENTS.md").read_text()
        # The block is the repository's own, so its level-1 heading stays.
        self.assertIn("\n# This is NOT the Next.js you know\n", result)
        self.assertEqual(result, _keeping_block(files["AGENTS.md"], original) + "\n" + mine)

    def _main(self, *args):
        """Run bootstrap.main() with these arguments; return (exit code, stdout)."""
        out = io.StringIO()
        with unittest.mock.patch.object(sys, "argv", ["bootstrap.py", *args]), \
                contextlib.redirect_stdout(out), self.assertRaises(SystemExit) as stop:
            bootstrap.main()
        return stop.exception.code, out.getvalue()

    def _assert_default_notices(self, output):
        notices = [line.strip() for line in output.splitlines() if line.startswith("  notice:")]
        self.assertEqual(notices, [
            "notice: ## Actions minutes is expected by default. "
            "Pass --no-actions-minutes-rules to leave it out where it is absent.",
            "notice: skipping SECURITY.md. Pass --private or --public to compare the reporting policy.",
        ])

    def _write_repo(self, files: dict, links: dict = None) -> None:
        """Write rendered files and their skill mirrors, then commit them."""
        links = bootstrap._links_for_files(files) if links is None else links
        for rel, text in files.items():
            self._write(rel, text)
        for rel, target in links.items():
            (self.repo / rel).parent.mkdir(parents=True, exist_ok=True)
            (self.repo / rel).symlink_to(target)
        self._commit_all()

    @staticmethod
    def _older_skill(text: str) -> str:
        """A validly stamped skill from an older template: stale, not edited."""
        body = bootstrap.read_stamp(text)[1]
        return bootstrap.stamp(body.replace("\n# Screenshot review\n", "\n# Screenshot review\n\nOlder text.\n", 1))

    def _v0_11_1_nextjs(self, screenshot_files: bool) -> str:
        """A committed v0.11.1-style Next.js repository; returns its own rules.

        With screenshot_files, it has the stamped screenshot-review skill (from
        an older template, so stale), its mirror and docs/screenshot-review.md,
        as every v0.11.1 Next.js repository did; without, its owner deleted them.
        """
        files = _render("nextjs", screenshots=True)
        skill, doc = bootstrap.SCREENSHOT_FILES
        if screenshot_files:
            files[skill] = self._older_skill(files[skill])
            self.assertTrue(bootstrap.stamp_is_valid(files[skill]))
        else:
            for rel in (skill, doc):
                del files[rel]
        mine = "### Stop and ask\n\n- Ask before touching billing.\n"
        files["AGENTS.md"] = _AGENTS_0_11_1_NEXTJS + "\n" + mine
        self._write_repo(files)
        return mine

    def test_a_0_11_1_nextjs_repository_keeps_and_updates_its_screenshot_files_without_the_flag(self):
        mine = self._v0_11_1_nextjs(screenshot_files=True)
        expected = _render("nextjs", screenshots=True)
        skill, doc = bootstrap.SCREENSHOT_FILES
        self.assertEqual(bootstrap.compare_repository(self.repo, expected)[skill][0], "stale")
        notice = (f"notice: screenshot review is on without --screenshots, because the repository "
                  f"has the template's {skill} and {doc}; pass --screenshots to silence this.")
        code, out = self._main("--adopt", str(self.repo), "--type", "nextjs", "--non-interactive",
                               "--replace-generated-sections")
        self.assertEqual(code, 0, out)
        self.assertIn(notice, out)
        self.assertIn(f"updated  {skill}", out)
        self.assertNotIn("  deleted  ", out)
        for rel in (skill, doc):
            self.assertEqual((self.repo / rel).read_text(), expected[rel])
        self.assertTrue((self.repo / ".claude/skills/screenshot-review").is_symlink())
        self.assertEqual(
            (self.repo / "AGENTS.md").read_text(),
            _keeping_block(expected["AGENTS.md"], _AGENTS_0_11_1_NEXTJS) + "\n" + mine,
        )
        code, out = self._main("--check", str(self.repo), "--type", "nextjs")
        self.assertEqual(code, 0, out)
        self.assertIn(notice, out)

    def test_a_swift_repository_keeps_and_updates_its_screenshot_files_without_the_flag(self):
        expected = _render("swift", screenshots=True)
        skill, doc = bootstrap.SCREENSHOT_FILES
        self._write_repo({**expected, skill: self._older_skill(expected[skill])})
        code, out = self._main("--adopt", str(self.repo), "--type", "swift", "--scheme", "App",
                               "--non-interactive")
        self.assertEqual(code, 0, out)
        self.assertIn(f"the template's {skill} and {doc}; pass --screenshots to silence this.", out)
        self.assertIn(f"updated  {skill}", out)
        self.assertNotIn("  deleted  ", out)
        for rel in (skill, doc):
            self.assertEqual((self.repo / rel).read_text(), expected[rel])
        code, out = self._main("--check", str(self.repo), "--type", "swift", "--scheme", "App")
        self.assertEqual(code, 0, out)

    def test_an_android_repository_keeps_and_updates_its_screenshot_files_without_the_flag(self):
        expected = _render("android", screenshots=True)
        skill, doc = bootstrap.SCREENSHOT_FILES
        self._write_repo({**expected, skill: self._older_skill(expected[skill])})
        code, out = self._main("--adopt", str(self.repo), "--type", "android", "--non-interactive")
        self.assertEqual(code, 0, out)
        self.assertIn(f"the template's {skill} and {doc}; pass --screenshots to silence this.", out)
        self.assertIn(f"updated  {skill}", out)
        self.assertNotIn("  deleted  ", out)
        for rel in (skill, doc):
            self.assertEqual((self.repo / rel).read_text(), expected[rel])
        code, out = self._main("--check", str(self.repo), "--type", "android")
        self.assertEqual(code, 0, out)

    def test_deleting_edited_screenshot_files_needs_the_flag_to_regenerate_them(self):
        files = _render("nextjs", screenshots=True)
        skill, doc = bootstrap.SCREENSHOT_FILES
        mirror = ".claude/skills/screenshot-review"
        self._write_repo({**files, skill: files[skill] + "\nOur rule.\n", doc: files[doc] + "\nOur rule.\n"})
        adopt = ("--adopt", str(self.repo), "--type", "nextjs", "--non-interactive")

        # Edited stamped copies still turn screenshot review on, and the
        # refusal says how to regenerate them.
        code, out = self._main(*adopt)
        self.assertEqual(code, 1, out)
        self.assertIn("pass --screenshots to silence this", out)
        lines = out.splitlines()
        for rel in (skill, doc):
            refusal = next(line for line in lines if line.startswith(f"  refused  {rel} "))
            self.assertIn("then delete the file and re-run with --screenshots to regenerate it", refusal)

        # Deleting them and re-running without the flag turns screenshot
        # review off: nothing is regenerated, and the hub's screenshot
        # sections now differ from that configuration, so adopt refuses and
        # changes nothing.
        for rel in (skill, doc):
            (self.repo / rel).unlink()
        _git(self.repo, "commit", "-qam", "drop edited screenshot files")
        code, out = self._main(*adopt)
        self.assertEqual(code, 1, out)
        self._assert_default_notices(out)
        self.assertIn("refused  AGENTS.md", out)
        self.assertIn("## Definition of done; ## Skills", out)
        self.assertIn("Nothing was changed.", out)
        for rel in (skill, doc):
            self.assertFalse(os.path.lexists(self.repo / rel), rel)
        self.assertTrue(os.path.islink(self.repo / mirror))
        self.assertEqual((self.repo / "AGENTS.md").read_text(), files["AGENTS.md"])

        # With the flag, they are regenerated and the repository is aligned.
        code, out = self._main(*adopt, "--screenshots")
        self.assertEqual(code, 0, out)
        for rel in (skill, doc):
            self.assertIn(f"wrote    {rel}", out)
            self.assertEqual((self.repo / rel).read_text(), files[rel])
        self.assertEqual(os.readlink(self.repo / mirror), "../../.agents/skills/screenshot-review")
        code, out = self._main("--check", str(self.repo), "--type", "nextjs")
        self.assertEqual(code, 0, out)

    def test_a_repositorys_own_screenshot_files_leave_screenshot_review_off(self):
        skill, doc = bootstrap.SCREENSHOT_FILES
        files = _render("nextjs")
        own = {
            doc: "# Screenshot review\n\nOur own process: compare each view with the design file.\n",
            skill: "---\nname: screenshot-review\ndescription: Our own screenshot process.\n---\n\n# Ours\n",
        }
        for rel, text in own.items():
            with self.subTest(rel):
                shutil.rmtree(self.repo)
                self.repo.mkdir()
                self._write_repo({**files, rel: text}, bootstrap._links_for_files(files))
                code, out = self._main("--adopt", str(self.repo), "--type", "nextjs", "--non-interactive")
                self.assertEqual(code, 0, out)
                self._assert_default_notices(out)
                self.assertIn("Nothing was changed.", out)
                self.assertEqual((self.repo / rel).read_text(), text)
                for other in (skill, doc, ".claude/skills/screenshot-review"):
                    if other != rel:
                        self.assertFalse(os.path.lexists(self.repo / other), other)
                code, out = self._main("--check", str(self.repo), "--type", "nextjs")
                self.assertEqual(code, 0, out)
                self.assertIn("Aligned.", out)

    def test_a_repository_without_screenshot_files_stays_without_them(self):
        mine = self._v0_11_1_nextjs(screenshot_files=False)
        code, out = self._main("--adopt", str(self.repo), "--type", "nextjs", "--non-interactive",
                               "--replace-generated-sections")
        self.assertEqual(code, 0, out)
        self._assert_default_notices(out)
        self.assertNotIn("screenshot-review", out)
        for rel in (*bootstrap.SCREENSHOT_FILES, ".claude/skills/screenshot-review"):
            self.assertFalse(os.path.lexists(self.repo / rel), rel)
        agents = (self.repo / "AGENTS.md").read_text()
        self.assertEqual(
            agents, _keeping_block(_render("nextjs")["AGENTS.md"], _AGENTS_0_11_1_NEXTJS) + "\n" + mine
        )
        self.assertNotIn("`screenshot-review`", agents)
        code, out = self._main("--check", str(self.repo), "--type", "nextjs")
        self.assertEqual(code, 0, out)

    def test_the_flag_writes_screenshot_files_into_a_repository_without_them(self):
        mine = self._v0_11_1_nextjs(screenshot_files=False)
        code, out = self._main("--adopt", str(self.repo), "--type", "nextjs", "--screenshots",
                               "--non-interactive", "--replace-generated-sections")
        self.assertEqual(code, 0, out)
        self._assert_default_notices(out)
        expected = _render("nextjs", screenshots=True)
        for rel in bootstrap.SCREENSHOT_FILES:
            self.assertIn(f"wrote    {rel}", out)
            self.assertEqual((self.repo / rel).read_text(), expected[rel])
        self.assertEqual(os.readlink(self.repo / ".claude/skills/screenshot-review"),
                         "../../.agents/skills/screenshot-review")
        self.assertEqual(
            (self.repo / "AGENTS.md").read_text(),
            _keeping_block(expected["AGENTS.md"], _AGENTS_0_11_1_NEXTJS) + "\n" + mine,
        )

    def _nextjs_config(self, *args):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            cfg = bootstrap.existing_repository_config(
                bootstrap.build_parser().parse_args(["--check", str(self.repo), "--type", "nextjs", *args]))
        return cfg, out.getvalue()

    def test_baseline_runner_opt_in_recognises_the_earlier_stamp_and_keeps_pins(self):
        marker = ".github/baseline-review-runner"
        rel = ".github/workflows/baseline-review.yml"
        files = _render("nextjs")
        self.assertNotIn(marker, files)
        self.assertIn("runs-on: ubuntu-slim", files[rel])
        self.assertEqual(bootstrap.generate_files(self._nextjs_config()[0]), files)

        # Simulate a repository whose action pins have moved independently.
        files[rel] = re.sub(r"actions/setup-node@\w+ # [^\n]+", "actions/setup-node@my-pin", files[rel])
        self._write_repo({**files, marker: "ubuntu-latest\n"})
        cfg = self._nextjs_config()[0]
        expected = bootstrap.generate_files(cfg)
        self.assertIn(marker, " ".join(filter(None, bootstrap._existing_notices(cfg))))
        self.assertEqual([path for path in files if files[path] != expected[path]], [rel])
        self.assertNotIn(marker, expected)
        self.assertIn("runs-on: ubuntu-latest", expected[rel])
        # v0.24.0, before the move to slim. The stamp ignores action pins.
        self.assertIn("sha256=ed5dc97eff70c9bd64f0a3e1edf36ca5312414c8984584482d3cf29828c9d40a", expected[rel])
        self.assertEqual(bootstrap.compare_repository(self.repo, expected)[rel][0], "stale")
        bootstrap.adopt_repository(self.repo, expected)
        actual = (self.repo / rel).read_text()
        self.assertTrue(bootstrap.stamp_is_valid(actual, True))
        self.assertIn("actions/setup-node@my-pin", actual)
        self.assertEqual(bootstrap.compare_repository(self.repo, expected)[rel][0], "same")
        self.assertEqual(bootstrap.adopt_repository(self.repo, expected), [])
        self.assertEqual((self.repo / marker).read_text(), "ubuntu-latest\n")
        self._write(marker, "ubuntu-slim")
        self._commit_all()
        self.assertEqual(bootstrap.generate_files(self._nextjs_config()[0]), _render("nextjs"))
        self.assertEqual(bootstrap.compare_repository(self.repo, _render("nextjs"))[rel][0], "stale")

    def test_runner_setting_never_excuses_edits_to_the_workflow(self):
        rel = bootstrap.NEXTJS_BASELINE_REVIEW_WORKFLOW
        self._write(bootstrap.NEXTJS_BASELINE_RUNNER, "ubuntu-latest")
        edited = _render("nextjs")[rel].replace("runs-on: ubuntu-slim", "runs-on: ubuntu-latest")
        self._write(rel, edited)
        self._commit_all()
        expected = {rel: bootstrap.generate_files(self._nextjs_config()[0])[rel]}
        self.assertEqual(bootstrap.compare_repository(self.repo, expected)[rel][0], "local-modified")
        self.assertEqual(bootstrap.adopt_repository(self.repo, expected)[0][0], "refused")
        self.assertEqual((self.repo / rel).read_text(), edited)

    def test_invalid_runner_aborts_before_any_writes(self):
        marker = bootstrap.NEXTJS_BASELINE_RUNNER

        def refused():
            for command in ("--check", "--adopt"):
                args = ["bootstrap.py", command, str(self.repo), "--type", "nextjs"]
                err = io.StringIO()
                with unittest.mock.patch.object(sys, "argv", args), contextlib.redirect_stderr(err), \
                        self.assertRaises(SystemExit) as caught:
                    bootstrap.main()
                self.assertEqual(caught.exception.code, 1)
                self.assertIn(marker, err.getvalue())
                self.assertFalse((self.repo / "AGENTS.md").exists())

        self._write(marker, "ubuntu-latest\n")
        refused()  # untracked
        self._commit_all()
        self._write(marker, "ubuntu-slim\n")
        refused()  # uncommitted
        (self.repo / marker).unlink()
        refused()  # uncommitted deletion
        for invalid in ("self-hosted", "ubuntu-latest\nmore", " ubuntu-slim", ""):
            self._write(marker, invalid)
            self._commit_all()
            refused()
        (self.repo / marker).unlink()
        (self.repo / marker).symlink_to("missing")
        refused()
        (self.repo / ".github").rename(self.repo / "other")
        (self.repo / ".github").symlink_to("other", target_is_directory=True)
        refused()
        args = bootstrap.build_parser().parse_args(["--check", str(self.repo), "--type", "simple"])
        self.assertNotIn(bootstrap.NEXTJS_BASELINE_REVIEW_WORKFLOW,
                         bootstrap.generate_files(bootstrap.existing_repository_config(args)))

    def test_existing_repository_config_keeps_generated_cloudflare_rules_and_app_dir(self):
        rules = bootstrap.generate_files(
            {"name": "sample", "repo_type": "nextjs", "postgres": False, "scheme": "App", "screenshots": False,
             "cloudflare_rules": True, "app_dir": "src/app"})
        cfg, _ = self._nextjs_config()
        self.assertEqual((cfg["cloudflare_rules"], cfg["app_dir"], cfg["nextjs_options_found"]), (False, "", []))
        self._write("AGENTS.md", rules["AGENTS.md"])
        cfg, _ = self._nextjs_config()
        self.assertEqual((cfg["cloudflare_rules"], cfg["app_dir"]), (True, "src/app"))
        self.assertEqual(cfg["nextjs_options_found"], ["--cloudflare-rules", "--app-dir src/app"])
        notice = bootstrap.nextjs_options_notice(cfg)
        self.assertIn("--cloudflare-rules and --app-dir src/app kept on", notice)
        # Without the flags, --check finds the generated hub aligned rather than
        # reporting the section as local and the router line as differing.
        files = bootstrap.generate_files(cfg)
        self.assertEqual(bootstrap.compare_repository(self.repo, files)["AGENTS.md"], ("same", None))
        cfg, _ = self._nextjs_config("--cloudflare-rules", "--app-dir", "src/app")
        self.assertEqual(cfg["nextjs_options_found"], [])
        self.assertIsNone(bootstrap.nextjs_options_notice(cfg))
        # An explicit --app-dir wins over the detected one.
        cfg, _ = self._nextjs_config("--app-dir", "app")
        self.assertEqual((cfg["app_dir"], cfg["nextjs_options_found"]), ("app", ["--cloudflare-rules"]))
        # Other types ignore the options, with a warning.
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            cfg = bootstrap.existing_repository_config(bootstrap.build_parser().parse_args(
                ["--check", str(self.repo), "--type", "python", "--cloudflare-rules", "--app-dir", "app"]))
        self.assertEqual((cfg["cloudflare_rules"], cfg["app_dir"]), (False, ""))
        self.assertIn("--cloudflare-rules is only used with --type nextjs; ignoring", out.getvalue())
        self.assertIn("--app-dir is only used with --type nextjs; ignoring", out.getvalue())

    def test_a_hand_written_cloudflare_section_above_project_specifics_is_not_taken_for_the_template(self):
        plain = _render("nextjs")
        generated, owned = bootstrap._split_project_specifics(plain["AGENTS.md"])
        own_section = bootstrap.CLOUDFLARE_SECTION + "\n\n- Production needs two approvals.\n\n"
        self._write("AGENTS.md", generated.replace("## GitHub operations\n", own_section + "## GitHub operations\n", 1)
                    + owned)
        self._commit_all()
        before = (self.repo / "AGENTS.md").read_text()
        cfg, out = self._nextjs_config()
        self.assertFalse(cfg["cloudflare_rules"])
        self.assertNotIn("kept on", out)
        files = bootstrap.generate_files(cfg)
        self.assertIn(("local", bootstrap.CLOUDFLARE_SECTION), bootstrap.compare_repository(self.repo, files)["AGENTS.md"][1])
        with contextlib.redirect_stdout(io.StringIO()):
            bootstrap.adopt_repository(self.repo, files, replace_generated=True, confirm=lambda sections: True)
        self.assertEqual((self.repo / "AGENTS.md").read_text(), before)
        # Edited template text counts as the repository's too.
        rules = bootstrap.generate_files({**cfg, "cloudflare_rules": True})["AGENTS.md"]
        self._write("AGENTS.md", rules.replace("for any environment", "for production", 1))
        self.assertFalse(self._nextjs_config()[0]["cloudflare_rules"])

    def test_an_earlier_released_cloudflare_section_keeps_the_option_and_is_updated(self):
        cfg = {"name": "sample", "repo_type": "nextjs", "postgres": False, "scheme": "App",
               "screenshots": False, "cloudflare_rules": True}
        rules = bootstrap.generate_files(cfg)["AGENTS.md"]
        section = dict(bootstrap._agents_sections(rules)[1])[bootstrap.CLOUDFLARE_SECTION]
        earlier = section.replace("with `wrangler secret` deploy immediately.",
                                  "with `wrangler secret` take effect at once.", 1)
        self._write("AGENTS.md", rules.replace(section, earlier, 1))
        self._commit_all()
        self.assertFalse(self._nextjs_config()[0]["cloudflare_rules"])
        released = bootstrap.CLOUDFLARE_SECTION_DIGESTS | {bootstrap.agents_guidance_digest(earlier)}
        with unittest.mock.patch.object(bootstrap, "CLOUDFLARE_SECTION_DIGESTS", released):
            found, out = self._nextjs_config()
            self.assertTrue(found["cloudflare_rules"])
            files = bootstrap.generate_files(found)
            self.assertIn(("differs", bootstrap.CLOUDFLARE_SECTION),
                          bootstrap.compare_repository(self.repo, files)["AGENTS.md"][1])
            with contextlib.redirect_stdout(io.StringIO()):
                bootstrap.adopt_repository(self.repo, files, replace_generated=True, confirm=lambda sections: True)
        self.assertEqual((self.repo / "AGENTS.md").read_text(), rules)

    def test_a_fenced_example_of_the_narrowed_router_line_turns_nothing_on(self):
        plain = _render("nextjs")
        example = "```markdown\n" + bootstrap.APP_DIR_LINES["app"] + "```\n\n"
        self._write("AGENTS.md", plain["AGENTS.md"].replace("## GitHub operations\n",
                                                            "## Example\n\n" + example + "## GitHub operations\n", 1))
        self.assertEqual(self._nextjs_config()[0]["app_dir"], "")
        self._write("AGENTS.md", plain["AGENTS.md"].replace(
            bootstrap.APP_ROUTER_LINE, "```\n" + bootstrap.APP_DIR_LINES["app"] + "```\n", 1))
        self.assertEqual(self._nextjs_config()[0]["app_dir"], "")
        # Nor an indented code block under the default line.
        self._write("AGENTS.md", plain["AGENTS.md"].replace(
            bootstrap.APP_ROUTER_LINE, bootstrap.APP_ROUTER_LINE + "\n    " + bootstrap.APP_DIR_LINES["app"], 1))
        self.assertEqual(self._nextjs_config()[0]["app_dir"], "")

    def test_hand_written_cloudflare_rules_under_project_specifics_stay_the_repository_own(self):
        plain = _render("nextjs")
        mine = ("## Project specifics\n\n### Stop and ask\n\n" + bootstrap.CLOUDFLARE_SECTION
                + "\n\nNever run `wrangler deploy` unasked.\n\n### Router\n\n"
                + bootstrap.APP_DIR_LINES["app"])
        generated, _ = bootstrap._split_project_specifics(plain["AGENTS.md"])
        self._write("AGENTS.md", generated + mine)
        self._commit_all()
        # Rules under Project specifics are not the generated ones: not detected.
        cfg, _ = self._nextjs_config()
        self.assertEqual((cfg["cloudflare_rules"], cfg["app_dir"]), (False, ""))
        # Asked for, the section is added above Project specifics, which stays as it was.
        cfg, _ = self._nextjs_config("--cloudflare-rules")
        files = bootstrap.generate_files(cfg)
        rows = bootstrap.compare_repository(self.repo, files)["AGENTS.md"][1]
        self.assertIn(("missing", bootstrap.CLOUDFLARE_SECTION), rows)
        bootstrap.adopt_repository(self.repo, files)
        text = (self.repo / "AGENTS.md").read_text()
        self.assertTrue(text.endswith(mine))
        self.assertEqual(text.count(bootstrap.CLOUDFLARE_SECTION + "\n"), 2)
        self.assertEqual(bootstrap.compare_repository(self.repo, files)["AGENTS.md"], ("same", None))
        # Detected from the generated section now, so a run without the flag keeps it.
        cfg, _ = self._nextjs_config()
        self.assertTrue(cfg["cloudflare_rules"])

    def test_released_actions_minutes_is_labelled_and_preserved_under_opt_out(self):
        files = _render("simple")
        section = bootstrap._load("AGENTS-actions-minutes.md")
        # The released rules must stay fixed when the current template changes.
        rules = """- Merge `main` into a pull request branch only to resolve a conflict GitHub
  reports or to pick up a change the pull request needs. Where branch
  protection does not require branches to be up to date, a merge that only
  keeps the branch current just adds a run.
- Run the local checks before pushing, and push a batch of fixes together, not
  one push per fix. Don't push while the pull request's CI is still running
  unless the push fixes that run.
- Write the pull request's title and body in full before opening it, and don't
  edit them afterwards, except to fix something wrong, such as a review
  finding.

This never overrides a required check or a review finding: when an update must
land, push it.
"""
        heading = "## Actions minutes"
        released_intro = (
            "This narrows *Autonomy and escalation*. Each push to a pull request, and each\n"
            "edit of its title or body, starts billed workflow runs."
        )
        previous_section = "\n\n".join((heading, released_intro, rules))
        previous_hub = files["AGENTS.md"].replace(section, previous_section, 1)
        self._write_repo({**files, "AGENTS.md": previous_hub})
        hub = self.repo / "AGENTS.md"
        args = ["--type", "simple", "--non-interactive"]
        opt_out = "--no-actions-minutes-rules"

        for flags in ([], [opt_out]):
            with self.subTest(flags=flags):
                code, out = self._main("--check", str(self.repo), *args, *flags)
                self.assertEqual(code, 1, out)
                self.assertIn("differs  ## Actions minutes  → matches an older release", out)
                self.assertEqual(hub.read_bytes(), previous_hub.encode())
                if flags:
                    self.assertIn("keeping the released ## Actions minutes", out)

        code, out = self._main("--adopt", str(self.repo), *args, opt_out)
        self.assertEqual(code, 1, out)
        self.assertIn("--replace-generated-sections", out)
        code, out = self._main("--adopt", str(self.repo), *args, opt_out, "--replace-generated-sections")
        self.assertEqual(code, 0, out)
        self.assertIn("keeping the released ## Actions minutes", out)
        self.assertEqual(hub.read_bytes(), files["AGENTS.md"].encode())

        hub.write_text(files["AGENTS.md"].replace("edits can\nstart", "edits can start", 1))
        code, out = self._main("--check", str(self.repo), *args)
        self.assertEqual(code, 1, out)
        self.assertIn("differs  ## Actions minutes", out)
        self.assertNotIn("matches an older release", out)

        hub.write_text(previous_hub.replace("just adds a run.", "adds another run.", 1))
        code, out = self._main("--check", str(self.repo), *args, opt_out)
        self.assertEqual(code, 1, out)
        self.assertNotIn("keeping the released ## Actions minutes", out)
        self.assertNotIn("matches an older release", out)
        self.assertIn("local    ## Actions minutes", out)

    def test_own_copy_repair_command_restores_missing_actions_minutes(self):
        source = Path(bootstrap.__file__).resolve().parent
        original = (source / "AGENTS.md").read_bytes()
        section = (source / "templates/AGENTS-actions-minutes.md").read_bytes() + b"\n"
        self.assertIn(section, original)
        self._write_repo({"AGENTS.md": original.replace(section, b"", 1).decode("utf-8")})
        (self.repo / "bootstrap.py").symlink_to(source / "bootstrap.py")
        (self.repo / "templates").symlink_to(source / "templates", target_is_directory=True)

        errors = validate_templates.check_own_template_copies("bootstrapper self", self.repo)
        hub_error = next(error for error in errors if "] AGENTS.md " in error)
        self.assertIn("## Actions minutes missing", hub_error)
        command = re.search(r"`(\./bootstrap\.py --adopt [^`]+)`", hub_error)
        self.assertIsNotNone(command, hub_error)
        result = subprocess.run(shlex.split(command.group(1)), cwd=self.repo, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual((self.repo / "AGENTS.md").read_bytes(), original)

    def test_adopt_adds_shared_guidance_and_preserves_both_local_copies(self):
        files = _render("simple", actions_minutes_rules=False)
        generated, owned = bootstrap._split_project_specifics(files["AGENTS.md"])
        authorization = bootstrap._load("AGENTS-upfront-authorization.md")
        minutes = "#" + bootstrap._load("AGENTS-actions-minutes.md")
        local = (owned + "\n### Stop and ask\n\n" + authorization + "\n" + minutes
                 + "\n### Notes\n\nKeep this.  \n")
        older = generated.replace(authorization + "\n", "", 1) + local
        self._write_repo({**files, "AGENTS.md": older})
        args = ["--type", "simple", "--non-interactive"]

        code, out = self._main("--check", str(self.repo), *args)
        self.assertEqual(code, 1, out)
        self.assertIn("## Actions minutes is expected by default", out)
        self.assertIn("differs  ## Autonomy and escalation", out)
        self.assertIn("missing  ## Actions minutes", out)
        self.assertEqual((self.repo / "AGENTS.md").read_bytes(), older.encode())

        code, out = self._main("--adopt", str(self.repo), *args, "--replace-generated-sections")
        self.assertEqual(code, 0, out)
        self.assertIn("## Actions minutes is expected by default", out)
        actual = (self.repo / "AGENTS.md").read_bytes()
        expected, _ = bootstrap._split_project_specifics(
            bootstrap.generate_files({
                "name": "sample", "repo_type": "simple", "postgres": False, "actions_minutes_rules": True,
            })["AGENTS.md"]
        )
        self.assertEqual(actual, (expected + local).encode())

        code, out = self._main("--check", str(self.repo), *args)
        self.assertEqual(code, 0, out)
        self.assertEqual(out.count("has an exact copy"), 2)
        self.assertNotIn("Omit --no-actions-minutes-rules to add the generated section", out)

    def test_actions_minutes_opt_out_across_check_and_adopt(self):
        args = ["--type", "nextjs", "--non-interactive"]
        opt_out = "--no-actions-minutes-rules"
        files = _render("nextjs", actions_minutes_rules=False)
        self._write_repo(files)
        hub = self.repo / "AGENTS.md"
        before = hub.read_bytes()

        code, out = self._main("--check", str(self.repo), *args)
        self.assertEqual(code, 1, out)
        self.assertIn("missing  ## Actions minutes", out)
        self.assertEqual(hub.read_bytes(), before)

        for command in ("--check", "--adopt"):
            with self.subTest(command=command):
                code, out = self._main(command, str(self.repo), *args, opt_out)
                self.assertEqual(code, 0, out)
                self.assertIn("--no-actions-minutes-rules leaves ## Actions minutes out", out)
                self.assertEqual(hub.read_bytes(), before)

        code, out = self._main("--adopt", str(self.repo), *args)
        self.assertEqual(code, 0, out)
        self.assertIn("## Actions minutes is expected by default", out)
        installed = hub.read_bytes()
        self.assertIn(b"## Actions minutes", installed)

        for command in ("--check", "--adopt"):
            with self.subTest(command=command):
                code, out = self._main(command, str(self.repo), *args, opt_out)
                self.assertEqual(code, 0, out)
                self.assertIn("keeping the released ## Actions minutes", out)
                self.assertIn("remove the generated section by hand", out)
                self.assertEqual(hub.read_bytes(), installed)

        for command in ("--check", "--adopt"):
            with self.subTest(command=command, explicit_opt_in=True):
                code, out = self._main(command, str(self.repo), *args, "--actions-minutes-rules")
                self.assertEqual(code, 0, out)
                self._assert_default_notices(out)
                self.assertEqual(hub.read_bytes(), installed)

    def test_actions_minutes_detection_ignores_symlinks_and_own_subsections(self):
        args = bootstrap.build_parser().parse_args(
            ["--check", str(self.repo), "--type", "python", "--no-actions-minutes-rules"]
        )
        section = bootstrap._load("AGENTS-actions-minutes.md")
        self._write("AGENTS.md", "## Project specifics\n\n#" + section)
        self.assertFalse(bootstrap.existing_repository_config(args)["actions_minutes_rules"])
        (self.repo / "AGENTS.md").unlink()
        self._write("target.md", section + "\n## Project specifics\n")
        (self.repo / "AGENTS.md").symlink_to("target.md")
        for nofollow in (bootstrap._NOFOLLOW, 0):
            with self.subTest(nofollow=nofollow), unittest.mock.patch.object(bootstrap, "_NOFOLLOW", nofollow):
                self.assertFalse(bootstrap.existing_repository_config(args)["actions_minutes_rules"])

    def test_actions_minutes_detection_does_not_read_a_nonregular_hub(self):
        (self.repo / "AGENTS.md").mkdir()
        args = bootstrap.build_parser().parse_args(
            ["--check", str(self.repo), "--type", "python", "--no-actions-minutes-rules"]
        )
        with unittest.mock.patch.object(bootstrap.os, "fdopen") as fdopen:
            self.assertFalse(bootstrap.existing_repository_config(args)["actions_minutes_rules"])
        fdopen.assert_not_called()

    def test_existing_repository_config_detects_screenshot_files(self):
        def config(*args):
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                cfg = bootstrap.existing_repository_config(
                    bootstrap.build_parser().parse_args(["--check", str(self.repo), *args]))
            return cfg, out.getvalue()

        skill, doc = bootstrap.SCREENSHOT_FILES
        cfg, _ = config("--type", "nextjs")
        self.assertEqual((cfg["screenshots"], cfg["screenshots_found"]), (False, []))
        cfg, _ = config("--type", "nextjs", "--screenshots")
        self.assertEqual((cfg["screenshots"], cfg["screenshots_found"]), (True, []))
        self.assertIsNone(bootstrap.screenshot_review_notice(cfg))

        # Only the template's copy of a file turns screenshot review on.
        rendered = _render("swift", screenshots=True)
        legacy = _LEGACY_FIXTURES["sources"]["v0.5.5"]
        legacy_doc = bootstrap._compose(
            legacy["docs-screenshot-review-common.md"], "PLATFORM_GUIDANCE", legacy["docs-screenshot-review-swift.md"])
        own_skill = "---\nname: screenshot-review\ndescription: Ours.\n---\n\n# Ours\n"
        example = f"{bootstrap.STAMP_PREFIX}{'0' * 64} -->"
        # Prettier puts a blank line between frontmatter and the stamp.
        formatted_skill = rendered[skill].replace("\n---\n<!--", "\n---\n\n<!--", 1)
        self.assertNotEqual(formatted_skill, rendered[skill])
        doc_stamp, doc_body = rendered[doc].split("\n", 1)
        self.assertTrue(doc_stamp.startswith(bootstrap.STAMP_PREFIX))
        cases = {
            "the repository's own doc": (doc, "# Our screenshot process\n", False),
            "stamped doc": (doc, rendered[doc], True),
            "edited stamped doc": (doc, rendered[doc] + "\nOurs.\n", True),
            "edited stamped doc with a thematic break": (doc, rendered[doc] + "\n---\n\nOurs.\n", True),
            "unstamped current doc": (doc, bootstrap.read_stamp(rendered[doc])[1], True),
            "unstamped v0.5.5 doc": (doc, legacy_doc, True),
            "edited unstamped v0.5.5 doc": (doc, legacy_doc + "\nOurs.\n", False),
            "the repository's own skill": (skill, own_skill, False),
            "edited stamped skill": (skill, rendered[skill] + "\nOurs.\n", True),
            # A stamp on the first non-blank line, or the first after the
            # frontmatter, marks the template's copy, even behind a byte-order
            # mark an editor added or with CRLF line ends, so the file is
            # refused as edited rather than dropped from the comparison. A
            # stamp anywhere else does not: indented, in a sentence, in a code
            # example, or after a line separator.
            "empty doc": (doc, "", False),
            "doc with a BOM before its stamp": (doc, "\ufeff" + rendered[doc], True),
            "doc with CRLF line ends": (doc, rendered[doc].replace("\n", "\r\n"), True),
            "skill with a BOM and CRLF line ends": (skill, "\ufeff" + rendered[skill].replace("\n", "\r\n"), True),
            "skill formatted by Prettier": (skill, formatted_skill, True),
            "skill with spaces and a tab on the line before its stamp": (
                skill, rendered[skill].replace("\n---\n<!--", "\n---\n \t\n<!--", 1), True),
            "doc with a blank line before its stamp": (doc, "\n" + rendered[doc], True),
            "skill with CR line ends": (skill, rendered[skill].replace("\n", "\r"), True),
            "doc with a damaged stamp": (doc, f"{bootstrap.STAMP_PREFIX}damaged -->\n{doc_body}", True),
            "doc with its stamp moved to the end": (doc, f"{doc_body}{doc_stamp}\n", False),
            "doc with its stamp indented": (doc, "\t" + rendered[doc], False),
            "the repository's own doc quoting the stamp": (
                doc, f"# Our screenshot process\n\nGenerated files start with {bootstrap.STAMP_PREFIX}... -->.\n", False),
            "the repository's own doc with a stamp in an indented code example": (
                doc, f"# Our screenshot process\n\nGenerated files start with:\n\n    {example}\n", False),
            "the repository's own doc with a stamp in a fenced code example": (
                doc, f"# Our screenshot process\n\nGenerated files start with:\n\n```html\n{example}\n```\n", False),
            "the repository's own doc with a stamp after U+2028": (doc, f"# Our screenshot process\u2028{example}\n", False),
            "the repository's own doc with a stamp after U+0085": (doc, f"# Our screenshot process\x85{example}\n", False),
            "the repository's own doc starting with U+2028 before a stamp": (doc, f"\u2028{example}\n", False),
            "the repository's own doc with a U+2028 line before a stamp": (doc, f"\u2028\n{example}\n", False),
            "the repository's own skill with U+2028 around its frontmatter": (
                skill, f"---\u2028name: screenshot-review\u2028---\u2028{example}\n", False),
            "the repository's own skill with a stamp in a fenced code example": (
                skill, f"{own_skill}\n~~~\n{example}\n~~~\n", False),
            "the repository's own skill with unclosed frontmatter": (skill, "---\nname: screenshot-review\n", False),
        }
        for label, (rel, text, found) in cases.items():
            with self.subTest(label):
                shutil.rmtree(self.repo / ".agents", ignore_errors=True)
                shutil.rmtree(self.repo / "docs", ignore_errors=True)
                self._write(rel, text)
                cfg, _ = config("--type", "swift", "--scheme", "App")
                self.assertEqual((cfg["screenshots"], cfg["screenshots_found"]), (found, [rel] if found else []))
                notice = bootstrap.screenshot_review_notice(cfg)
                if found:
                    self.assertIn(f"the template's {rel}; pass --screenshots to silence this.", notice)
                    self.assertIn("re-run with --screenshots", notice)
                else:
                    self.assertIsNone(notice)
        cfg, out = config("--type", "python", "--screenshots")
        self.assertEqual((cfg["screenshots"], cfg["screenshots_found"]), (False, []))
        self.assertIn(bootstrap.SCREENSHOTS_IGNORED.removeprefix("warning: "), out)

    def test_stamped_screenshot_skill_is_never_deleted_without_the_flag(self):
        skill = bootstrap.SCREENSHOT_FILES[0]
        text = _render("nextjs", screenshots=True)[skill]
        cases = {
            # Another type never generates it: the usual (--type) refusal.
            "python": (skill, _render("python")),
            # A copy outside its own folder is not detected, so the render
            # lacks the skill; it is refused rather than deleted as orphaned.
            "nextjs, relocated": (".agents/skills/shots/SKILL.md", _render("nextjs")),
        }
        for label, (rel, files) in cases.items():
            with self.subTest(label):
                shutil.rmtree(self.repo / ".agents", ignore_errors=True)
                shutil.rmtree(self.repo / ".git", ignore_errors=True)
                self._write(rel, text)
                self._commit_all()
                report = bootstrap.compare_repository(self.repo, files)
                self.assertEqual(report[rel][0], "other-type")
                self.assertIn("with --screenshots", report[rel][1])
                self.assertIn(rel, report[bootstrap.TYPE_MISMATCH][1])
                actions = bootstrap.adopt_repository(self.repo, files)
                self.assertEqual([(a, r) for a, r, _ in actions], [("refused", bootstrap.TYPE_MISMATCH)])
                self.assertEqual((self.repo / rel).read_text(), text)

    def test_retired_guidance_is_removed_only_when_unedited(self):
        heading = "## Project specifics\n\n"
        mine = "- Ask before touching billing.\n"
        cases = {
            "first": (heading + _GUIDANCE_0_6 + "\n" + mine, heading + mine),
            "after the repository's rules": (
                heading + mine + "\n" + _GUIDANCE_0_6, heading + mine,
            ),
            "only guidance": (heading + _GUIDANCE_0_6, "## Project specifics\n"),
            "v0.5 paragraph": (
                heading + _GUIDANCE_0_5 + "\n" + mine, heading + mine,
            ),
            "before a later heading": (
                heading + mine + "\n" + _GUIDANCE_0_6 + "\n## Later\n\nOurs.\n",
                heading + mine + "\n## Later\n\nOurs.\n",
            ),
            "before a subheading": (
                heading + _GUIDANCE_0_6 + "\n### Tooling\n\nOurs.\n",
                heading + "### Tooling\n\nOurs.\n",
            ),
        }
        for name, (owned, expected) in cases.items():
            with self.subTest(name):
                self.assertEqual(bootstrap._strip_retired_guidance(owned), expected)
        edited_0_5 = _GUIDANCE_0_5.replace("say so\nexplicitly", "say so")
        kept = {
            "edited": heading + edited_0_5 + "\n" + mine,
            "fenced": heading + "```text\n" + _GUIDANCE_0_5 + "```\n\n" + mine,
            "indented": heading + "".join("    " + line for line in _GUIDANCE_0_5.splitlines(True))
            + "\n" + mine,
            "under a list item": heading + "- Template note:\n\n"
            + "".join("  " + line for line in _GUIDANCE_0_5.splitlines(True)) + "\n" + mine,
            "hard line break": heading + _GUIDANCE_0_5.replace("\n", "  \n", 1) + "\n" + mine,
            "under a later heading": heading + mine + "\n## Template history\n\n" + _GUIDANCE_0_5,
            "under a subheading": heading + mine + "\n### Historical template notes\n\n" + _GUIDANCE_0_5,
            "under an empty subheading": heading + "###\n\n" + _GUIDANCE_0_5,
            "in an HTML comment": heading + "<!--\n\n" + _GUIDANCE_0_5 + "\n-->\n\n" + mine,
            "beside an HTML block": heading + _GUIDANCE_0_5 + "\n<details>\n\nOurs.\n\n</details>\n",
            "none": heading + mine,
        }
        for name, owned in kept.items():
            with self.subTest(name):
                self.assertEqual(bootstrap._strip_retired_guidance(owned), owned)
        # Removing guidance leaves the repository's own text byte for byte,
        # including a hard line break and blank lines at the end.
        for name, tail in {"hard break": "- Last rule.  \n", "blank lines": "- Last rule.\n\n\n"}.items():
            with self.subTest(name):
                self.assertEqual(
                    bootstrap._strip_retired_guidance(heading + _GUIDANCE_0_6 + "\n" + tail),
                    heading + tail,
                )
                self.assertEqual(
                    bootstrap._strip_retired_guidance(heading + tail.rstrip("\n") + "\n\n" + _GUIDANCE_0_6),
                    heading + tail.rstrip("\n") + "\n",
                )
        # An edited first paragraph stays; the unedited second one goes.
        edited_0_6 = _GUIDANCE_0_6.replace("say so\nexplicitly", "say so")
        first = edited_0_6.split("\n\n")[0] + "\n"
        self.assertEqual(
            bootstrap._strip_retired_guidance(heading + edited_0_6 + "\n" + mine),
            heading + first + "\n" + mine,
        )

    def test_adopt_refuses_local_sections_outside_project_specifics(self):
        files = _render()
        original = "## Prime directives\n\nOnly ours.\n\n" + files["AGENTS.md"]
        self._write("AGENTS.md", original)
        self._commit_all()
        actions = bootstrap.adopt_repository(self.repo, files)
        refused = [a for a in actions if a[1] == "AGENTS.md"]
        self.assertEqual(refused[0][0], "refused")
        self.assertIn("## Prime directives", refused[0][2])
        self.assertEqual((self.repo / "AGENTS.md").read_text(), original)

    def test_adopt_refuses_differing_generated_sections_unless_asked(self):
        files = _render()
        owned = (
            "\n<!-- gh-agent-kit:work-tracking:start -->\n\n"
            "### Work tracking\n\nUse the repository backlog.\n\n"
            "<!-- gh-agent-kit:work-tracking:end -->\n"
        )
        edited = files["AGENTS.md"].replace(
            "## Definition of done\n\n", "## Definition of done\n\nLocal edit.\n\n", 1
        ) + owned
        self.assertNotEqual(edited, files["AGENTS.md"] + owned)
        self._write("AGENTS.md", edited)
        self._commit_all()
        actions = bootstrap.adopt_repository(self.repo, files)
        row = next(a for a in actions if a[1] == "AGENTS.md")
        self.assertEqual(row[0], "refused")
        self.assertIn("## Definition of done", row[2])
        self.assertEqual((self.repo / "AGENTS.md").read_text(), edited)

        actions = bootstrap.adopt_repository(self.repo, files, replace_generated=True)
        row = next(a for a in actions if a[1] == "AGENTS.md")
        self.assertEqual(row[0], "updated")
        self.assertIn("replaced: ## Definition of done", row[2])
        self.assertEqual((self.repo / "AGENTS.md").read_text(), files["AGENTS.md"] + owned)

    def test_adopt_refuses_to_modify_files_outside_a_clean_git_tree(self):
        files = _render()
        original = self._agents_missing_a_section(files)
        self._write("AGENTS.md", original)
        # Not a git work tree: an existing AGENTS.md must not be modified.
        actions = {rel: action for action, rel, _ in bootstrap.adopt_repository(self.repo, files)}
        self.assertEqual(actions["AGENTS.md"], "refused")
        # A git work tree with an uncommitted change to the file: also refused.
        self._commit_all()
        self._write("AGENTS.md", original + "\nUncommitted.\n")
        actions = {rel: action for action, rel, _ in bootstrap.adopt_repository(self.repo, files)}
        self.assertEqual(actions["AGENTS.md"], "refused")
        self.assertEqual((self.repo / "AGENTS.md").read_text(), original + "\nUncommitted.\n")
    def test_adopt_refuses_text_before_the_first_heading(self):
        files = _render()
        original = "Local preface the template does not have.\n\n" + self._agents_missing_a_section(files)
        self._write("AGENTS.md", original)
        self._commit_all()
        actions = {rel: action for action, rel, _ in bootstrap.adopt_repository(self.repo, files)}
        self.assertEqual(actions["AGENTS.md"], "refused")
        self.assertEqual((self.repo / "AGENTS.md").read_text(), original)

    def test_adopt_refuses_a_duplicated_generated_heading(self):
        files = _render()
        agents = self._agents_missing_a_section(files)
        original = agents.replace("## Commits\n", "## Branches\n\nLocal duplicate rule.\n\n## Commits\n", 1)
        self.assertNotEqual(original, agents)
        self._write("AGENTS.md", original)
        self._commit_all()
        actions = {rel: action for action, rel, _ in bootstrap.adopt_repository(self.repo, files)}
        self.assertEqual(actions["AGENTS.md"], "refused")
        self.assertEqual((self.repo / "AGENTS.md").read_text(), original)

    def test_indented_project_specifics_line_is_not_the_boundary(self):
        files = _render()
        agents = self._agents_missing_a_section(files)
        original = agents.replace("## Branches\n\n", "## Branches\n\n    ## Project specifics\n\n", 1)
        self.assertNotEqual(original, agents)
        self._write("AGENTS.md", original)
        self._commit_all()
        bootstrap.adopt_repository(self.repo, files, True, confirm=lambda sections: True)
        result = (self.repo / "AGENTS.md").read_text()
        for heading in ("## Commits", "## Skills", "## Project specifics"):
            self.assertEqual(result.count(f"\n{heading}\n"), 1, heading)

    def test_moved_next_dev_block_is_reported_and_refused(self):
        files = _render("nextjs")
        block = bootstrap._nextjs_rules_block(files["AGENTS.md"])
        moved = files["AGENTS.md"].replace(block, "", 1).lstrip("\n") + "\n" + block + "\n"
        self._write("AGENTS.md", moved)
        self._commit_all()
        status, rows = bootstrap.compare_repository(self.repo, files)["AGENTS.md"]
        self.assertEqual(status, "differs")
        self.assertIn(("local", bootstrap.NEXTJS_BLOCK_MOVED), rows)
        actions = {rel: (action, detail) for action, rel, detail in bootstrap.adopt_repository(self.repo, files, True)}
        self.assertEqual(actions["AGENTS.md"][0], "refused")
        self.assertIn("back to the top", actions["AGENTS.md"][1])
        self.assertEqual((self.repo / "AGENTS.md").read_text(), moved)

    def test_missing_next_dev_block_is_restored(self):
        files = _render("nextjs")
        block = bootstrap._nextjs_rules_block(files["AGENTS.md"])
        self._write("AGENTS.md", files["AGENTS.md"].replace(block, "", 1).lstrip("\n"))
        self._commit_all()
        status, rows = bootstrap.compare_repository(self.repo, files)["AGENTS.md"]
        self.assertIn(("missing", "(`next dev` block)"), rows)
        bootstrap.adopt_repository(self.repo, files)
        self.assertTrue((self.repo / "AGENTS.md").read_text().startswith(block))

    def test_dangling_skill_mirrors_are_reported_and_removed(self):
        files = _render()
        mirrors = self.repo / ".claude/skills"
        mirrors.mkdir(parents=True)
        (mirrors / "retired-skill").symlink_to("../../.agents/skills/retired-skill")
        (mirrors / "elsewhere").symlink_to("../../no/such/place")
        self._write(".agents/skills/repo-skill/SKILL.md", "---\nname: repo-skill\n---\n# Ours\n")
        (mirrors / "repo-skill").symlink_to("../../.agents/skills/repo-skill")
        self._commit_all()
        report = bootstrap.compare_repository(self.repo, files)
        self.assertEqual(report[".claude/skills/retired-skill"][0], "dangling")
        self.assertEqual(report[".claude/skills/elsewhere"][0], "dangling")
        self.assertNotIn(".claude/skills/repo-skill", report)
        actions = {rel: action for action, rel, _ in bootstrap.adopt_repository(self.repo, files)}
        self.assertEqual(actions[".claude/skills/retired-skill"], "deleted")
        self.assertFalse((mirrors / "retired-skill").is_symlink())
        self.assertEqual(actions[".claude/skills/elsewhere"], "refused")
        self.assertTrue((mirrors / "elsewhere").is_symlink())
        self.assertTrue((mirrors / "repo-skill").is_symlink())

    def test_wrong_type_is_refused_before_anything_changes(self):
        nextjs = _render("nextjs")
        for rel, content in nextjs.items():
            self._write(rel, content)
        self._commit_all()
        before = subprocess.run(["git", "-C", str(self.repo), "status", "--porcelain"],
                                capture_output=True, text=True, check=True).stdout
        files = _render("simple")
        report = bootstrap.compare_repository(self.repo, files)
        self.assertIn(".agents/skills/local-validation-nextjs/SKILL.md", report[bootstrap.TYPE_MISMATCH][1])
        actions = bootstrap.adopt_repository(self.repo, files)
        self.assertEqual([(action, rel) for action, rel, _ in actions], [("refused", bootstrap.TYPE_MISMATCH)])
        self.assertTrue((self.repo / ".agents/skills/local-validation-nextjs/SKILL.md").is_file())
        after = subprocess.run(["git", "-C", str(self.repo), "status", "--porcelain"],
                               capture_output=True, text=True, check=True).stdout
        self.assertEqual(after, before)

    def test_type_check_finds_another_types_skills_wherever_the_scan_would_delete_them(self):
        simple, nextjs = _render("simple"), _render("nextjs")
        skill = nextjs[".agents/skills/local-validation-nextjs/SKILL.md"]
        padded = bootstrap.read_stamp(skill)[1] + "x" * (1 << 20) + "\n"
        late_stamp = padded + f"{bootstrap.STAMP_PREFIX}{bootstrap._digest(padded)} -->\n"
        self.assertTrue(bootstrap.stamp_is_valid(late_stamp))
        self.assertGreater(late_stamp.index(bootstrap.STAMP_PREFIX), 1 << 20)
        cases = {
            "canonical path": (".agents/skills/local-validation-nextjs/SKILL.md", skill, True),
            "relocated folder": (".agents/skills/nextjs-checks/SKILL.md", skill, True),
            "nested folder": (".agents/skills/old/local-validation-nextjs/SKILL.md", skill, True),
            "stamp past 1 MiB": (".agents/skills/big/SKILL.md", late_stamp, True),
            "repository's own folder": (
                ".agents/skills/local-validation-nextjs/SKILL.md",
                "---\nname: local-validation-nextjs\n---\nExample: " + bootstrap.STAMP_PREFIX + "0" * 64 + " -->\n",
                False),
        }
        for label, (rel, content, mismatch) in cases.items():
            with self.subTest(label):
                shutil.rmtree(self.repo / ".agents", ignore_errors=True)
                self._write(rel, content)
                report = bootstrap.compare_repository(self.repo, simple)
                self.assertEqual(bootstrap.TYPE_MISMATCH in report, mismatch, report.get(bootstrap.TYPE_MISMATCH))

    @unittest.skipIf(hasattr(os, "geteuid") and os.geteuid() == 0, "root ignores file permissions")
    def test_unreadable_other_type_skill_is_not_deleted(self):
        nextjs, simple = _render("nextjs"), _render("simple")
        rel = ".agents/skills/local-validation-nextjs/SKILL.md"
        self._write(rel, nextjs[rel])
        self._commit_all()
        (self.repo / rel).chmod(0)
        try:
            actions = {path: action for action, path, _ in bootstrap.adopt_repository(self.repo, simple)}
        finally:
            (self.repo / rel).chmod(0o644)
        self.assertEqual(actions[rel], "refused")
        self.assertTrue((self.repo / rel).is_file())

    @unittest.skipIf(hasattr(os, "geteuid") and os.geteuid() == 0, "root ignores file permissions")
    def test_unreachable_skill_target_is_not_dangling(self):
        files = _render()
        self._write(".agents/skills/repo-skill/SKILL.md", "---\nname: repo-skill\n---\n# Ours\n")
        (self.repo / ".claude/skills").mkdir(parents=True)
        (self.repo / ".claude/skills/repo-skill").symlink_to("../../.agents/skills/repo-skill")
        self._commit_all()
        skills = self.repo / ".agents/skills"
        skills.chmod(0)
        try:
            self.assertNotIn(".claude/skills/repo-skill", bootstrap._dangling_mirrors(self.repo, {}))
        finally:
            skills.chmod(0o755)
        self.assertTrue((self.repo / ".claude/skills/repo-skill").is_symlink())

    def test_symlinked_skill_read_does_not_block_on_a_fifo(self):
        files = _render()
        outside = Path(self._tmp.name) / "fifo-skill"
        outside.mkdir()
        os.mkfifo(outside / "SKILL.md")
        (self.repo / ".agents/skills").mkdir(parents=True)
        (self.repo / ".agents/skills/custom").symlink_to(outside)
        done = []
        worker = threading.Thread(target=lambda: done.append(bootstrap.compare_repository(self.repo, files)), daemon=True)
        worker.start()
        worker.join(10)
        self.assertTrue(done, "compare_repository blocked on a FIFO behind a symlinked skill")
        self.assertNotIn(".agents/skills/custom", done[0])

    def test_symlinked_skill_names_survive_crlf_and_a_cut_character(self):
        files = _render()
        cases = {
            "folded YAML name": "---\nname: >-\n  pull-requests\n---\n# Not the template\n",
            "crlf": "---\r\nname: pull-requests\r\n---\r\n# Not the template\r\n",
            "cut multibyte": "---\nname: pull-requests\n---\n" + "\u00e9" * 40,
        }
        (self.repo / ".agents/skills").mkdir(parents=True)
        for label, text in cases.items():
            with self.subTest(label):
                outside = Path(self._tmp.name) / f"skill-{label.replace(' ', '-')}"
                outside.mkdir()
                (outside / "SKILL.md").write_bytes(text.encode())
                link = self.repo / ".agents/skills/custom"
                if link.is_symlink():
                    link.unlink()
                link.symlink_to(outside)
                with unittest.mock.patch.object(bootstrap, "SYMLINKED_SKILL_READ_LIMIT", 33):
                    report = bootstrap.compare_repository(self.repo, files)
                self.assertEqual(report[".agents/skills/custom"][0], "shadowed")

    def test_symlinked_skill_folder_with_a_template_name_is_shadowed(self):
        files = _render()
        outside = Path(self._tmp.name) / "shared-skill"
        outside.mkdir()
        (outside / "SKILL.md").write_text("---\nname: pull-requests\n---\n# Not the template\n")
        (self.repo / ".agents/skills").mkdir(parents=True)
        (self.repo / ".agents/skills/custom").symlink_to(outside)
        report = bootstrap.compare_repository(self.repo, files)
        self.assertEqual(report[".agents/skills/custom"][0], "shadowed")
        self.assertEqual(report[".agents/skills/pull-requests/SKILL.md"][0], "shadowed")
        actions = {rel: action for action, rel, _ in bootstrap.adopt_repository(self.repo, files)}
        self.assertEqual(actions[".agents/skills/custom"], "refused")
        self.assertEqual((outside / "SKILL.md").read_text(), "---\nname: pull-requests\n---\n# Not the template\n")

    def test_non_utf8_locale_renders_and_reports_cleanly(self):
        env = {
            "PATH": os.environ.get("PATH", "/usr/bin:/bin"), "LC_ALL": "en_US.ISO8859-1",
            "LANG": "en_US.ISO8859-1", "PYTHONUTF8": "0", "PYTHONIOENCODING": "",
        }
        root = Path(bootstrap.__file__).resolve().parent
        script = (
            "import bootstrap\n"
            "f = bootstrap.generate_files({'name': 's', 'repo_type': 'simple', 'postgres': False})\n"
            "assert '\\u2026' in f['AGENTS.md'] and '\\u00e2\\u20ac' not in f['AGENTS.md']\n"
        )
        render = subprocess.run([sys.executable, "-c", script], cwd=root, env=env, capture_output=True)
        self.assertEqual(render.returncode, 0, render.stderr.decode(errors="replace"))
        # The --check report prints an em dash on its first line.
        check = subprocess.run(
            [sys.executable, str(root / "bootstrap.py"), "--check", str(self.repo), "--type", "simple"],
            env=env, capture_output=True,
        )
        self.assertIn(check.returncode, (0, 1), check.stderr.decode(errors="replace"))
        self.assertNotIn(b"Traceback", check.stderr)

    def test_adopt_never_writes_through_symlinks(self):
        files = _render()
        outside = Path(self._tmp.name) / "outside.md"
        (self.repo / "README.md").symlink_to(outside)  # dangling
        (self.repo / "docs").symlink_to(Path(self._tmp.name))
        actions = {rel: action for action, rel, _ in bootstrap.adopt_repository(self.repo, files)}
        self.assertEqual(actions["README.md"], "refused")
        self.assertEqual(actions["docs/branch-protection-runbook.md"], "refused")
        self.assertFalse(outside.exists())
        self.assertFalse((Path(self._tmp.name) / "branch-protection-runbook.md").exists())

    def test_adopt_refuses_ignored_untracked_agents(self):
        files = _render()
        self._write(".gitignore", "AGENTS.md\n")
        self._commit_all()
        original = files["AGENTS.md"].replace("## Definition of done\n\n", "## Definition of done\n\nX.\n\n", 1)
        self._write("AGENTS.md", original)
        actions = {rel: action for action, rel, _ in bootstrap.adopt_repository(self.repo, files, True)}
        self.assertEqual(actions["AGENTS.md"], "refused")
        self.assertEqual((self.repo / "AGENTS.md").read_text(), original)

    def test_adopt_refuses_crlf_files(self):
        files = _render()
        crlf = self._agents_missing_a_section(files).replace("\n", "\r\n").encode()
        (self.repo / "AGENTS.md").write_bytes(crlf)
        self._commit_all()
        actions = {rel: action for action, rel, _ in bootstrap.adopt_repository(self.repo, files)}
        self.assertEqual(actions["AGENTS.md"], "refused")
        self.assertEqual((self.repo / "AGENTS.md").read_bytes(), crlf)
    def test_check_treats_project_specifics_as_repository_owned(self):
        files = _render()
        self._write("AGENTS.md", files["AGENTS.md"] + "\n- Only ours.\n\n## Local notes\n\nMore.\n")
        status, _ = bootstrap.compare_repository(self.repo, files)["AGENTS.md"]
        self.assertEqual(status, "same")

    def test_ambiguous_structure_is_local(self):
        files = _render()
        generated, owned = bootstrap._split_project_specifics(files["AGENTS.md"])
        setext = generated.replace("## Definition of done\n\n", "## Definition of done\n\nOur rules\n---------\n\n", 1)
        rows = bootstrap.compare_agents(files["AGENTS.md"], setext + owned)
        self.assertIn(("local", "(setext heading: Our rules)"), rows)
        subsection = generated.replace("## Definition of done\n\n", "## Definition of done\n\n### Ours\n\nX.\n\n", 1)
        rows = bootstrap.compare_agents(files["AGENTS.md"], subsection + owned)
        self.assertIn(("local", "## Definition of done › ### Ours"), rows)

    def test_adopt_rewrites_through_a_new_inode(self):
        files = _render()
        outside = Path(self._tmp.name) / "linked-agents"
        outside.write_text(self._agents_missing_a_section(files))
        self._git_init()
        os.link(outside, self.repo / "AGENTS.md")
        _git(self.repo, "add", "-A")
        _git(self.repo, "commit", "-q", "-m", "init")
        bootstrap.adopt_repository(self.repo, files)
        self.assertEqual(outside.read_text(), self._agents_missing_a_section(files))
        self.assertEqual((self.repo / "AGENTS.md").read_text(), files["AGENTS.md"])
    def test_contained_headings_in_generated_sections_are_local(self):
        files = _render()
        generated, owned = bootstrap._split_project_specifics(files["AGENTS.md"])
        for container in ("> ## Local policy", "- ## Local policy", "1. ### Local policy"):
            edited = generated.replace(
                "## Definition of done\n\n", f"## Definition of done\n\n{container}\n\n", 1
            )
            rows = bootstrap.compare_agents(files["AGENTS.md"], edited + owned)
            self.assertIn(("local", f"## Definition of done › {container}"), rows)

    def test_contained_setext_headings_are_local(self):
        files = _render()
        generated, owned = bootstrap._split_project_specifics(files["AGENTS.md"])
        edited = generated.replace(
            "## Definition of done\n\n",
            "## Definition of done\n\n> Local policy\n> ------------\n>\n> Keep this.\n\n", 1,
        )
        rows = bootstrap.compare_agents(files["AGENTS.md"], edited + owned)
        self.assertIn(("local", "(setext heading: Local policy)"), rows)

    def test_replacement_requires_confirmation_when_a_confirmer_is_given(self):
        files = _render()
        edited = files["AGENTS.md"].replace("## Definition of done\n\n", "## Definition of done\n\nX.\n\n", 1)
        self._write("AGENTS.md", edited)
        self._commit_all()
        seen = []
        actions = {rel: action for action, rel, _ in bootstrap.adopt_repository(
            self.repo, files, True, confirm=lambda sections: seen.append(sections) or False
        )}
        self.assertEqual(seen, [["## Definition of done"]])
        self.assertEqual(actions["AGENTS.md"], "refused")
        self.assertEqual((self.repo / "AGENTS.md").read_text(), edited)
        bootstrap.adopt_repository(self.repo, files, True, confirm=lambda sections: True)
        self.assertEqual((self.repo / "AGENTS.md").read_text(), files["AGENTS.md"])

    def test_ambiguity_in_repository_owned_text_is_ignored(self):
        files = _render()
        tail = "\nOur heading\n-----------\n\n```\nunclosed\n"
        self._write("AGENTS.md", files["AGENTS.md"] + tail)
        status, _ = bootstrap.compare_repository(self.repo, files)["AGENTS.md"]
        self.assertEqual(status, "same")

    def test_lone_carriage_returns_are_refused(self):
        files = _render()
        self._write("AGENTS.md", self._agents_missing_a_section(files).replace("\n", "\r", 3))
        self._commit_all()
        actions = {rel: action for action, rel, _ in bootstrap.adopt_repository(self.repo, files)}
        self.assertEqual(actions["AGENTS.md"], "refused")
    def test_a_per_file_failure_does_not_abort_the_run(self):
        files = _render()
        original = bootstrap._adopt_file

        def flaky(repo_dir, rel, *args):
            if rel == "README.md":
                raise FileExistsError(17, "File exists")
            return original(repo_dir, rel, *args)

        bootstrap._adopt_file = flaky
        try:
            actions = {rel: action for action, rel, _ in bootstrap.adopt_repository(self.repo, files)}
        finally:
            bootstrap._adopt_file = original
        self.assertEqual(actions["README.md"], "refused")
        self.assertEqual(actions["AGENTS.md"], "wrote")

    def test_directory_swapped_for_symlink_after_the_scan_is_refused(self):
        files = _render()
        outside = Path(self._tmp.name) / "elsewhere"
        outside.mkdir()
        report = bootstrap.compare_repository(self.repo, files)  # .github does not exist yet
        (self.repo / ".github").symlink_to(outside)
        original = bootstrap.compare_repository
        bootstrap.compare_repository = lambda repo_dir, files: report
        try:
            actions = {rel: action for action, rel, _ in bootstrap.adopt_repository(self.repo, files)}
        finally:
            bootstrap.compare_repository = original
        self.assertEqual(actions[".github/workflows/pr-title-check.yml"], "refused")
        self.assertEqual(list(outside.iterdir()), [])
        self.assertEqual(actions["AGENTS.md"], "wrote")

    def test_failed_new_file_leaves_nothing_behind(self):
        files = {"deep/dir/new.txt": "content\n"}
        original = bootstrap._create_anchored

        def failing(parent, name, text, exact_mode=None):
            original(parent, name, text[:2], exact_mode)
            raise OSError(28, "No space left on device")

        bootstrap._create_anchored = failing
        try:
            actions = bootstrap.adopt_repository(self.repo, files)
        finally:
            bootstrap._create_anchored = original
        self.assertEqual(actions[0][0], "refused")
        self.assertEqual(list(self.repo.iterdir()), [])

    def test_rewrite_refused_when_the_file_changes_after_it_was_read(self):
        files = _render()
        self._write("AGENTS.md", self._agents_missing_a_section(files))
        self._commit_all()
        original = bootstrap._create_anchored
        edited = self._agents_missing_a_section(files) + "\nConcurrent edit.\n"

        def edit_then_create(parent, name, text, exact_mode=None):
            (self.repo / "AGENTS.md").write_text(edited)
            original(parent, name, text, exact_mode)

        bootstrap._create_anchored = edit_then_create
        try:
            actions = {rel: action for action, rel, _ in bootstrap.adopt_repository(
                self.repo, {"AGENTS.md": files["AGENTS.md"]}
            )}
        finally:
            bootstrap._create_anchored = original
        self.assertEqual(actions["AGENTS.md"], "refused")
        self.assertEqual((self.repo / "AGENTS.md").read_text(), edited)
        self.assertEqual([p.name for p in self.repo.iterdir() if p.name.endswith(".tmp")], [])
    @unittest.skipIf(hasattr(os, "geteuid") and os.geteuid() == 0, "root ignores file permissions")
    def test_unreadable_file_is_reported_and_the_run_continues(self):
        files = _render()
        self._write("README.md", "# Mine\n")
        (self.repo / "README.md").chmod(0)
        try:
            status, _ = bootstrap.compare_repository(self.repo, files)["README.md"]
            self.assertEqual(status, "unreadable")
            actions = {rel: action for action, rel, _ in bootstrap.adopt_repository(self.repo, files)}
        finally:
            (self.repo / "README.md").chmod(0o644)
        self.assertEqual(actions["README.md"], "refused")
        self.assertEqual(actions["AGENTS.md"], "wrote")

    def test_reordered_generated_sections_are_drift(self):
        files = _render()
        preamble, sections = bootstrap._agents_sections(files["AGENTS.md"])
        titles = [title for title, _ in sections]
        a, b = titles.index("## Branches"), titles.index("## Commits")
        sections[a], sections[b] = sections[b], sections[a]
        swapped = preamble + "".join(body for _, body in sections)
        rows = bootstrap.compare_agents(files["AGENTS.md"], swapped)
        self.assertIn(("differs", "(order of generated sections)"), rows)
        self._write("AGENTS.md", swapped)
        self._commit_all()
        actions = {rel: action for action, rel, _ in bootstrap.adopt_repository(self.repo, files)}
        self.assertEqual(actions["AGENTS.md"], "refused")

    def test_longer_fence_hides_inner_fence_and_headings(self):
        text = "## A\n\n````md\n```\n## Project specifics\n```\n````\n\n## B\n"
        _, sections = bootstrap._agents_sections(text)
        self.assertEqual([heading for heading, _ in sections], ["## A", "## B"])
        self.assertEqual(bootstrap._split_project_specifics(text), (text, None))
        self.assertIn("(code fence left open at end of file)", bootstrap._markdown_ambiguities("```\n## A\n"))

    def test_adopt_reports_missing_gitignore_entries_without_writing_them(self):
        files = _render()
        self._write(".gitignore", "node_modules/\n!.worktrees/keep\n")
        self._commit_all()
        actions = {rel: (action, detail) for action, rel, detail in bootstrap.adopt_repository(self.repo, files)}
        self.assertEqual(actions[".gitignore"][0], "updated")
        self.assertIn("missing entries by hand", actions[".gitignore"][1])
        self.assertIn(".worktrees/", actions[".gitignore"][1])
        block = bootstrap._split_managed_block(files[".gitignore"])[1]
        self.assertEqual((self.repo / ".gitignore").read_text(), "node_modules/\n!.worktrees/keep\n\n" + block)

    def test_nextjs_block_is_kept_and_not_compared(self):
        files = _render("nextjs")
        repo_block = (
            "<!-- BEGIN:nextjs-agent-rules -->\n\n# Newer Next.js text\n\n<!-- END:nextjs-agent-rules -->"
        )
        template_block = bootstrap._nextjs_rules_block(files["AGENTS.md"])
        mine = files["AGENTS.md"].replace(template_block, repo_block, 1)
        rows = bootstrap.compare_agents(files["AGENTS.md"], mine)
        self.assertTrue(all(status == "same" for status, _ in rows), rows)
        rebuilt = bootstrap.rebuild_agents(files["AGENTS.md"], mine)
        self.assertIn("# Newer Next.js text", rebuilt)

    def test_adopt_refuses_a_rebuild_around_an_indented_fence(self):
        # A fence indented four columns pairs with a later real fence, so the
        # scan reads the sections between them as code. A heading added under
        # one of them must still stop a rebuild rather than be dropped.
        files = _render()
        edited = files["AGENTS.md"].replace(
            "## Development workflow\n\n", "## Development workflow\n\n    ```\n    example\n\n", 1,
        ).replace("## Branches\n\n", "## Branches\n\n### Ours\n\nKeep this.\n\n", 1)
        rows = bootstrap.compare_agents(files["AGENTS.md"], edited)
        self.assertIn(("local", "(code fence indented four or more columns: ```)"), rows)
        self.assertIn(("local", "(generated heading read as code: ## Branches)"), rows)
        self._write("AGENTS.md", edited)
        self._commit_all()
        actions = {rel: (action, detail) for action, rel, detail in
                   bootstrap.adopt_repository(self.repo, files, replace_generated=True, confirm=lambda _: True)}
        self.assertEqual(actions["AGENTS.md"][0], "refused")
        self.assertIn("fix this structure", actions["AGENTS.md"][1])
        self.assertEqual((self.repo / "AGENTS.md").read_text(), edited)

    def test_adopt_refuses_a_rebuild_around_an_html_block(self):
        # CommonMark reads a fence line inside an HTML block as HTML, but the
        # scan would open a fence there and read the user's section after it
        # as code, so a rebuild would drop that section.
        files = _render()
        fence = "`" * 3
        # `source` is a block tag in GitHub's cmark-gfm though not in CommonMark.
        for opener, closer in (("<!-- old example", "-->"), ("<details><pre>", "</pre></details>"),
                               ("<source", "")):
            with self.subTest(opener):
                edited = files["AGENTS.md"].replace(
                    "\n## Project specifics\n",
                    f"\n{opener}\n{fence}\n{closer}\n\n## My rules\n\nKeep this.\n\n{fence}sh\nmake\n{fence}\n\n"
                    "\n## Project specifics\n", 1,
                )
                rows = bootstrap.compare_agents(files["AGENTS.md"], edited)
                self.assertIn(("local", f"(HTML block: {opener})"), rows)
                self._write("AGENTS.md", edited)
                self._commit_all()
                actions = {rel: (action, detail) for action, rel, detail in bootstrap.adopt_repository(
                    self.repo, files, replace_generated=True, confirm=lambda _: True)}
                self.assertEqual(actions["AGENTS.md"][0], "refused")
                self.assertEqual((self.repo / "AGENTS.md").read_text(), edited)

    def test_html_inside_a_fence_or_a_line_of_text_is_not_an_html_block(self):
        files = _render()
        edited = files["AGENTS.md"].replace(
            "## Project specifics",
            "Text with <kbd>Ctrl</kbd> inline and an <https://example.com> link.\n\n"
            "```html\n<!-- example -->\n<details>\n```\n\n## Project specifics", 1,
        )
        rows = bootstrap.compare_agents(files["AGENTS.md"], edited)
        self.assertFalse([row for row in rows if row[1].startswith("(HTML block")], rows)

    def test_replacement_prompt_lists_missing_sections(self):
        files = _render()
        edited = files["AGENTS.md"].replace("## Definition of done\n\n", "## Definition of done\n\nX.\n\n", 1)
        generated, owned = bootstrap._split_project_specifics(edited)
        _, sections = bootstrap._agents_sections(generated)
        branches = dict(sections)["## Branches"]
        self._write("AGENTS.md", edited.replace(branches, "", 1))
        self._commit_all()
        seen = []
        bootstrap.adopt_repository(self.repo, files, replace_generated=True,
                                   confirm=lambda sections: seen.extend(sections) or True)
        self.assertIn("## Definition of done", seen)
        self.assertIn("## Branches (missing; will be added)", seen)

    def test_headings_inside_code_fences_are_not_sections(self):
        text = "## Tooling\n\n```sh\n# 1. Format check\ncargo fmt\n```\n\n## Next\n"
        _, sections = bootstrap._agents_sections(text)
        self.assertEqual([heading for heading, _ in sections], ["## Tooling", "## Next"])

    def test_claude_md_without_import_is_reported(self):
        files = _render()
        self._write("CLAUDE.md", "Follow AGENTS.md for all project instructions.\n")
        status, detail = bootstrap.compare_repository(self.repo, files)["CLAUDE.md"]
        self.assertEqual(status, "differs")
        self.assertIn("does not import AGENTS.md", detail)

    def test_owned_manifest_and_swift_substitutions(self):
        for repo_type, screenshots in itertools.product(bootstrap.TEMPLATE_SKILLS, (False, True)):
            cfg = {"name": "sample", "repo_type": repo_type, "postgres": False,
                   "scheme": "My App", "destination": "macos", "xcodegen": True,
                   "screenshots": screenshots}
            files = bootstrap.generate_files(cfg)
            owned = bootstrap.template_owned_paths(cfg)
            self.assertEqual({path for path, text in files.items() if bootstrap.read_stamp(text, bootstrap._is_yaml(path))[0]},
                             set(owned))
            self.assertNotIn("docs/lint-baseline.md", owned)
            self.assertNotIn("docs/advisory-baseline.md", owned)
            for path in owned:
                self.assertTrue(bootstrap.stamp_is_valid(files[path], bootstrap._is_yaml(path)), path)
                self.assertNotRegex(files[path], r"__[A-Z_]+__|# <<[A-Z_]+>>")
            self.assertEqual(bootstrap.generate_links(cfg), bootstrap._links_for_files(files))

    def test_screenshot_review_is_generated_only_with_the_flag(self):
        skill, mirror = bootstrap.SCREENSHOT_FILES[0], ".claude/skills/screenshot-review"
        for repo_type, screenshots in itertools.product(bootstrap.TEMPLATE_SKILLS, (False, True)):
            with self.subTest(repo_type=repo_type, screenshots=screenshots):
                cfg = {"name": "sample", "repo_type": repo_type, "postgres": False,
                       "scheme": "App", "screenshots": screenshots}
                files = bootstrap.generate_files(cfg)
                agents = " ".join(files["AGENTS.md"].split())
                on = screenshots and repo_type in bootstrap.SCREENSHOT_TYPES
                self.assertEqual(bootstrap.screenshot_review(cfg), on)
                for paths in (files, bootstrap.template_owned_paths(cfg)):
                    self.assertEqual(skill in paths, on)
                    self.assertEqual(bootstrap.SCREENSHOT_REVIEW in paths, on)
                self.assertEqual(mirror in bootstrap.generate_links(cfg), on)
                self.assertEqual("`screenshot-review`" in agents, on)
                self.assertIn("Never capture live or private data", agents)
                self.assertNotIn("capability-conditional", agents)
                self.assertEqual(
                    "follow the repository's documented screenshot-review process when present." in agents,
                    not on,
                )

    @staticmethod
    def _legacy_docs(table):
        # The checked-in fixture holds the historical docs only; the workflow
        # rows are rebuilt from the real release tags by the validator.
        return {path: digests for path, digests in table.items() if not path.endswith(".yml")}

    def test_workflows_carry_a_yaml_stamp_on_their_first_line(self):
        for repo_type in ("nextjs", "simple", "rust"):
            files = _render(repo_type)
            owned = [p for p in bootstrap.template_owned_paths({"repo_type": repo_type}) if p.endswith(".yml")]
            self.assertIn(".github/workflows/release-please.yml", owned)
            self.assertEqual(bootstrap.NEXTJS_BASELINE_REVIEW_WORKFLOW in owned, repo_type == "nextjs")
            for path in owned:
                with self.subTest(repo_type=repo_type, path=path):
                    self.assertTrue(files[path].startswith(bootstrap.YAML_STAMP_PREFIX), path)
                    self.assertTrue(bootstrap.stamp_is_valid(files[path], bootstrap._is_yaml(path)))
                    self.assertNotIn("<!--", files[path].splitlines()[0])
        crlf = bootstrap.stamp("name: x\r\non: push\r\n", is_yaml=True, template="x.yml")
        self.assertTrue(crlf.split("\n", 1)[0].endswith("\r"))
        self.assertEqual(bootstrap.read_stamp(crlf, True)[1], "name: x\r\non: push\r\n")

    def test_released_workflow_bodies_are_stale_and_customised_ones_are_kept(self):
        files = _render("simple")
        rel = ".github/workflows/pr-title-check.yml"
        released = subprocess.run(
            ["git", "-C", str(Path(bootstrap.__file__).parent), "show", "v0.8.0:templates/pr-title-check.yml"],
            capture_output=True, text=True,
        )
        if released.returncode:
            _skip_without_tags(self, released.stderr)
        self._write(rel, released.stdout)
        self._commit_all()
        self.assertEqual(bootstrap.compare_repository(self.repo, files)[rel][0], "stale")
        actions = {path: action for action, path, _ in bootstrap.adopt_repository(self.repo, files)}
        self.assertEqual(actions[rel], "updated")
        # Adopt keeps the repository's own action pin, so the released pin stays
        # even after the template's pin moves on.
        old_pin = re.search(r"uses: (\S+)@(\S+) # (\S+)", released.stdout)
        new_pin = re.search(r"uses: (\S+)@(\S+) # (\S+)", files[rel])
        expected = files[rel].replace(f"@{new_pin[2]} # {new_pin[3]}", f"@{old_pin[2]} # {old_pin[3]}", 1)
        self.assertEqual((self.repo / rel).read_text(), expected)
        customised = released.stdout + "# our own step\n"
        self._write(rel, customised)
        self._commit_all()
        self.assertEqual(bootstrap.compare_repository(self.repo, files)[rel][0], "local-modified")
        actions = {path: action for action, path, _ in bootstrap.adopt_repository(self.repo, files)}
        self.assertNotEqual(actions.get(rel), "updated")
        self.assertEqual((self.repo / rel).read_text(), customised)

    def test_dependabot_pin_bumps_keep_a_workflow_owned_and_survive_adopt(self):
        files = _render("simple")
        rel = ".github/workflows/pr-title-check.yml"
        pin = re.search(r"uses: (\S+)@(\S+) # (\S+)", files[rel])
        bumped = files[rel].replace(f"@{pin[2]} # {pin[3]}", "@" + "a" * 40 + " # v99.0.0", 1)
        self.assertNotEqual(bumped, files[rel])
        self.assertTrue(bootstrap.stamp_is_valid(bumped, True))
        self._write(rel, bumped)
        self._commit_all()
        self.assertEqual(bootstrap.compare_repository(self.repo, files)[rel][0], "same")
        # An older release body with a bumped pin is stale; adopt keeps the bump.
        released = subprocess.run(
            ["git", "-C", str(Path(bootstrap.__file__).parent), "show", "v0.8.0:templates/pr-title-check.yml"],
            capture_output=True, text=True,
        )
        if released.returncode:
            _skip_without_tags(self, released.stderr)
        old_pin = re.search(r"uses: (\S+)@(\S+) # (\S+)", released.stdout)
        old_bumped = released.stdout.replace(f"@{old_pin[2]} # {old_pin[3]}", "@" + "b" * 40 + " # v98.0.0", 1)
        self._write(rel, old_bumped)
        self._commit_all()
        self.assertEqual(bootstrap.compare_repository(self.repo, files)[rel][0], "stale")
        actions = {path: action for action, path, _ in bootstrap.adopt_repository(self.repo, files)}
        self.assertEqual(actions[rel], "updated")
        written = (self.repo / rel).read_text()
        self.assertIn("@" + "b" * 40 + " # v98.0.0", written)
        self.assertTrue(bootstrap.stamp_is_valid(written, True))
        self.assertEqual(bootstrap._unpinned(written), bootstrap._unpinned(files[rel]))
        # Any other edit still breaks ownership.
        self._write(rel, written.replace("timeout-minutes: 5", "timeout-minutes: 50"))
        self._commit_all()
        self.assertEqual(bootstrap.compare_repository(self.repo, files)[rel][0], "local-modified")

    def test_title_subject_pattern_rejects_a_capital_start_and_a_final_full_stop(self):
        for repo_type in ("nextjs", "python", "swift", "rust", "simple"):
            with self.subTest(repo_type):
                body = _render(repo_type)[".github/workflows/pr-title-check.yml"]
                pattern = re.compile(re.search(r"subjectPattern: (.+)", body)[1])
                for subject in ("add a thing", "x", "bump to v1.2", "keep 3.14 as is"):
                    self.assertTrue(pattern.search(subject), subject)
                for subject in ("Add a thing", "add a thing.", "trail off...", "add a thing. ", "add a thing.\t", "add a thing "):
                    self.assertIsNone(pattern.search(subject), subject)
    def test_adopt_reports_kept_pins_that_differ_from_the_template(self):
        files = _render("simple")
        rel = ".github/workflows/pr-title-check.yml"
        released = subprocess.run(
            ["git", "-C", str(Path(bootstrap.__file__).parent), "show", "v0.8.0:templates/pr-title-check.yml"],
            capture_output=True, text=True,
        )
        if released.returncode:
            _skip_without_tags(self, released.stderr)
        template_pin = re.search(r"uses: (\S+)@(\S+) # (\S+)", files[rel])
        old_pin = re.search(r"uses: (\S+)@(\S+) # (\S+)", released.stdout)
        for body, reported in (
            (released.stdout.replace(f"@{old_pin[2]} # {old_pin[3]}", "@" + "b" * 40 + " # v98.0.0", 1), True),
            (released.stdout.replace(f"@{old_pin[2]} # {old_pin[3]}", f"@{template_pin[2]} # {template_pin[3]}", 1), False),
        ):
            with self.subTest(reported=reported):
                self._write(rel, body)
                self._commit_all()
                rows = {path: (action, detail) for action, path, detail in bootstrap.adopt_repository(self.repo, files)}
                self.assertEqual(rows[rel][0], "updated")
                if reported:
                    self.assertIn(
                        f"kept this repository's pins that differ from the template: "
                        f"{template_pin[1]}@{'b' * 12} (v98.0.0; template: {template_pin[2][:12]}, {template_pin[3]})",
                        rows[rel][1],
                    )
                else:
                    self.assertEqual(rows[rel][1], "stale template-owned file brought up to date")

    def test_every_legacy_workflow_source_is_a_current_template_file(self):
        for rel, names in bootstrap._LEGACY_WORKFLOW_SOURCES.items():
            for name in names:
                with self.subTest(rel=rel, name=name):
                    self.assertTrue((bootstrap.TEMPLATES_DIR / name).is_file())

    def test_unstamped_reviewer_agent_is_classified_without_a_legacy_row(self):
        files = _render()
        rel = ".claude/agents/fresh-eyes-reviewer.md"
        body = bootstrap.read_stamp(files[rel])[1]
        for text, state in ((body, "stale"), (body + "\nOurs.\n", "local-modified")):
            with self.subTest(state):
                self._write(rel, text)
                self.assertEqual(bootstrap.compare_repository(self.repo, files)[rel][0], state)

    def test_adopt_refuses_a_release_workflow_whose_called_test_lacks_an_input(self):
        files = _render("nextjs")
        rel = ".github/workflows/release-please.yml"
        old_test = "name: test\non:\n  workflow_call:\n    inputs:\n      full:\n        type: boolean\njobs: {}\n"
        self._write(".github/workflows/test.yml", old_test)
        self._write(rel, bootstrap.read_stamp(files[rel], True)[1])
        self._commit_all()
        before = (self.repo / rel).read_text()
        rows = {path: (action, detail) for action, path, detail in bootstrap.adopt_repository(self.repo, files)}
        self.assertEqual(rows[rel][0], "refused")
        self.assertIn("does not declare input(s)", rows[rel][1])
        self.assertEqual((self.repo / rel).read_text(), before)
        self._write(".github/workflows/test.yml", files[".github/workflows/test.yml"])
        self._commit_all()
        rows = {path: action for action, path, _ in bootstrap.adopt_repository(self.repo, files)}
        self.assertEqual(rows[rel], "updated")

    def test_v0_1_0_default_release_workflow_is_recognised(self):
        released = subprocess.run(
            ["git", "-C", str(Path(bootstrap.__file__).parent), "show", "v0.1.0:templates/release-please-nextjs.yml"],
            capture_output=True, text=True,
        )
        if released.returncode:
            _skip_without_tags(self, released.stderr)
        default = re.sub(r"(?m)^# <<[A-Z_]+>>\n", "", released.stdout)
        files = _render("nextjs")
        rel = ".github/workflows/release-please.yml"
        self._write(rel, default)
        self.assertEqual(bootstrap.compare_repository(self.repo, files)[rel][0], "stale")

    def test_pin_tolerance_covers_only_real_action_refs(self):
        base = (
            "name: x\njobs:\n  a:\n    steps:\n"
            "      - uses: actions/checkout@aaaa # v1\n"
            "      - uses: \"owner/tool@bbbb\"\n"
            "      - uses: ./actions/local@cccc\n"
            "      - run: |\n          echo uses: owner/x@dddd\n"
        )
        stamped = bootstrap.stamp(base, is_yaml=True, template="x.yml")
        cases = {
            "bumped pin and comment": ("actions/checkout@aaaa # v1", "actions/checkout@eeee # v2", True),
            "bumped quoted pin": ('"owner/tool@bbbb"', '"owner/tool@ffff"', False),
            "trailing spaces": ("actions/checkout@aaaa # v1", "actions/checkout@eeee   ", True),
            "swapped owner": ("actions/checkout@aaaa", "evil/checkout@aaaa", False),
            "local action path": ("./actions/local@cccc", "./actions/local@zzzz", False),
            "text inside run": ("owner/x@dddd", "owner/x@zzzz", False),
        }
        for label, (old, new, valid) in cases.items():
            with self.subTest(label):
                self.assertEqual(bootstrap.stamp_is_valid(stamped.replace(old, new, 1), True), valid)
        # Quote and escape edits on two action lines would fold the lines
        # between them into one scalar in the shipped baseline workflow.
        baseline = _render("nextjs")[bootstrap.NEXTJS_BASELINE_REVIEW_WORKFLOW]
        lines = baseline.splitlines(keepends=True)
        actions = sorted(bootstrap._uses_lines(lines))
        first, second = lines[actions[0]], lines[actions[1]]
        lines[actions[0]] = first[: first.index("uses: ") + 6] + '"actions/checkout@x\\" #\n'
        lines[actions[1]] = second[: second.index("uses: ") + 6] + 'actions/setup-node@x # "\n'
        self.assertFalse(bootstrap.stamp_is_valid("".join(lines), True))
        # A control character in a tolerated comment would make the file unparsable.
        lines = baseline.splitlines(keepends=True)
        for char in ("\x00", "\x81", "\x9f", "\ufffe"):
            with self.subTest(repr(char)):
                lines = baseline.splitlines(keepends=True)
                lines[actions[0]] = lines[actions[0]].rstrip("\n") + char + "\n"
                self.assertFalse(bootstrap.stamp_is_valid("".join(lines), True))

    def test_each_file_type_reads_only_its_own_stamp_form(self):
        example = "```text\n" + bootstrap.YAML_STAMP_PREFIX + "0" * 64 + "\n```\n"
        markdown = bootstrap.stamp("# Doc\n\n" + example)
        self.assertIn(example, markdown)
        self.assertTrue(bootstrap.stamp_is_valid(markdown))
        workflow = bootstrap.stamp("name: x\n", is_yaml=True, template="x.yml")
        moved = "on: push\n" + workflow
        self.assertFalse(bootstrap.stamp_is_valid(moved, True))
        self.assertFalse(bootstrap.stamp_is_valid(workflow))

    def test_carried_pins_never_reach_a_new_occurrence(self):
        expected = "steps:\n  - uses: a/b@new1 # v2\n  - uses: a/b@new2 # v2\n"
        current = "steps:\n  - uses: a/b@mine # v3\n"
        self.assertEqual(
            bootstrap._carry_pins(expected, current),
            "steps:\n  - uses: a/b@mine # v3\n  - uses: a/b@new2 # v2\n",
        )

    def test_yaml_stamp_keeps_a_bom_at_the_start(self):
        body = "\ufeffname: x\non: push\n"
        stamped = bootstrap.stamp(body, is_yaml=True, template="x.yml")
        self.assertTrue(stamped.startswith("\ufeff" + bootstrap.YAML_STAMP_PREFIX))
        self.assertEqual(bootstrap.read_stamp(stamped, True)[1], body)
        self.assertTrue(bootstrap.stamp_is_valid(stamped, True))

    def test_declared_inputs_follow_only_the_root_workflow_call_path(self):
        head = "name: test\non:\n  workflow_call:\n    inputs:\n"
        cases = {
            "inputs text in a description": (
                head + "      e2e:\n        type: boolean\n        description: |\n"
                "          inputs:\n            full: example\n", ["e2e"]),
            "workflow_call text in a name": (
                "name: 'workflow_call: inputs: full'\non:\n  push:\n", None),
            "quoted input keys": (head + "      \"e2e\":\n        type: boolean\n      'full':\n        type: boolean\n",
                                  ["e2e", "full"]),
            "dedented comment": (head + "# a note\n      e2e:\n        type: boolean\n      full:\n        type: boolean\n",
                                 ["e2e", "full"]),
            "inline inputs mapping": (head.replace("    inputs:\n", "    inputs: {e2e: {type: boolean}}\n"),
                                      bootstrap._UNVERIFIABLE),
            "inline on mapping": ("on: {workflow_call: {}}\n", bootstrap._UNVERIFIABLE),
            "no inputs": ("on:\n  workflow_call:\njobs: {}\n", []),
        }
        for label, (text, expected) in cases.items():
            with self.subTest(label):
                self.assertEqual(bootstrap._declared_inputs(text), expected)

    def test_unverifiable_called_workflow_is_refused_by_name_not_guessed(self):
        files = _render("nextjs")
        rel = ".github/workflows/release-please.yml"
        self._write(".github/workflows/test.yml", "on:\n  workflow_call:\n    inputs: {e2e: {type: boolean}, full: {type: boolean}}\n")
        problems = bootstrap._undeclared_inputs(self.repo, bootstrap.read_stamp(files[rel], True)[1])
        self.assertEqual(problems, [
            "cannot verify the inputs .github/workflows/test.yml declares; check them by hand"
            " (line 3 is outside the YAML subset: 'inputs: {e2e: {type: boolean}, full: {type: boolean}}')"
        ])

    def test_scalars_never_hide_or_fake_an_action(self):
        hidden = "steps:\n  - name: |\n      label\n    uses: actions/checkout@one\n"
        self.assertEqual(len(bootstrap._uses_lines(hidden.splitlines(keepends=True))), 1)
        quoted = "steps:\n  - run: \"echo start\n      uses: owner/x@one\n      done\"\n"
        self.assertEqual(bootstrap._uses_lines(quoted.splitlines(keepends=True)), {})
        flow = "steps:\n  - {name: a,\n     uses: actions/checkout@one}\n"
        self.assertEqual(bootstrap._unpinned(flow), flow)

    def test_strict_reader_agrees_with_pyyaml_or_refuses(self):
        import yaml

        def truth(text):
            try:
                data = yaml.safe_load(text)
            except yaml.YAMLError:
                return "error"
            on = data.get("on", data.get(True)) if isinstance(data, dict) else None
            if isinstance(on, str):
                return [] if on == "workflow_call" else None
            if isinstance(on, list):
                return [] if "workflow_call" in on else None
            if not isinstance(on, dict) or "workflow_call" not in on:
                return None
            call = on["workflow_call"] or {}
            return list((call.get("inputs") or {}) if isinstance(call, dict) else {})

        head = "name: t\non:\n  workflow_call:\n    inputs:\n"
        corpus = [
            head + '      e2e:\n        type: boolean\n        description: "example\n      full:\n        type: boolean"\n',
            head + "      e2e:\n        description: |\n          inputs:\n            full: x\n",
            head + "      e2e:\n        description: 'a\n      full: b'\n",
            head + "      e2e: {type: boolean,\n      full: x}\n",
            head + "      e2e: &a\n        type: boolean\n      full: *a\n",
            head + "      e2e:\n        description: some text\n          full: x\n",
            head + "      - e2e\n",
            head + "# c\n      e2e: {}\n      full: {}\n",
            head + "      e2e: {}  # full: no\n",
            head + '      e2e:\n        description: "a # b: c"\n      full: {}\n',
            "true:\n  workflow_call:\n    inputs:\n      full: {}\n",
            '"on":\n  workflow_call:\n    inputs:\n      full: {}\n',
            head + "      e2e: {type: boolean]\n      full: {type: boolean}\n",
            head + "      e2e: {type: *a}\n",
            head + '      e2e:\n        description: "a\\q"\n',
            head + "      e2e:\n        description: |0\n          x\n",
            head + "      e2e:\n        description: |++\n          x\n",
            "on: push, workflow_call\n",
            head + "      e2e:\n        type: boolean\n        description: |9\n          x\n      full:\n        type: boolean\n",
            head + "      e2e:\n        description: |\n            x\n          y\n      full: {}\n",
            head + "      e2e:\n        description: ]\n      full: {}\n",
            head + "      e2e:\n        description: foo:\tbar\n      full: {}\n",
            head + "      e2e:\n        description: -\tfoo\n      full: {}\n",
            head + "      e2e: {}\n      full: {}\ntrue: push\n",
            head + "      true: {}\n",
            "on:\n  - push\n  - workflow_call\n",
            head + "      e2e: {}\n      full: {}\n# bad\x81\n",
            head + "      e2e: {}\n      full: {}\nname: foo\t\n",
            "on: workflow_call\u00a0\n",
            head + "      e2e: {}\n      full: {}\n0x1: push\n",
            head + "      2001-12-15: {}\n",
            head + "      on: {}\n",
            head + "      e2e: {}\n      full: {}\nname: |\n    \n  x\n",
            "on: |-\n  workflow_call\n",
            "on: work flow_call\n",
            "on: [push, workflow_call]\n",
            "on: push\n",
            "on:\n  workflow_call:\n    inputs:\n      e2e: {}\njobs:\n  a:\n    steps:\n      - run: |\n          inputs:\n      - name: x\n",
        ]
        for name in ("nextjs", "python", "rust", "swift"):
            render = _render(name)[".github/workflows/test.yml"]
            # Shipped workflows must be readable, not merely refused.
            self.assertIsNot(bootstrap._declared_inputs(render), bootstrap._UNVERIFIABLE, name)
            corpus.append(render)
        for text in corpus:
            with self.subTest(text[:60]):
                mine = bootstrap._declared_inputs(text)
                if mine is bootstrap._UNVERIFIABLE:
                    continue
                expected = truth(text)
                self.assertNotEqual(expected, "error", text)
                self.assertEqual(None if mine is None else sorted(mine), None if expected is None else sorted(expected))

    def test_another_types_release_workflow_is_never_replaced(self):
        tools = Path(bootstrap.__file__).parent
        rel = ".github/workflows/release-please.yml"
        cases = {
            "gated adopted as simple": ("release-please-gated.yml", "simple", "local-modified"),
            "nextjs adopted as python": ("release-please-nextjs.yml", "python", "local-modified"),
            "simple adopted as python": ("release-please-simple.yml", "python", "local-modified"),
            "gated adopted as python": ("release-please-gated.yml", "python", "stale"),
        }
        for label, (name, repo_type, state) in cases.items():
            with self.subTest(label):
                # A fresh repository per case: adopt writes the other files.
                self.repo = Path(self._tmp.name) / f"legacy-{name}-{repo_type}"
                self.repo.mkdir()
                released = subprocess.run(
                    ["git", "-C", str(tools), "show", f"v0.8.0:templates/{name}"], capture_output=True, text=True,
                )
                if released.returncode:
                    _skip_without_tags(self, released.stderr)
                files = _render(repo_type)
                self._write(rel, released.stdout)
                self._commit_all()
                status, detail = bootstrap.compare_repository(self.repo, files)[rel]
                self.assertEqual(status, state)
                if state == "local-modified":
                    self.assertIn(name, detail)
                    self.assertIn("check --type", detail)
                    rows = {path: (action, why) for action, path, why in bootstrap.adopt_repository(self.repo, files)}
                    self.assertEqual(rows[rel][0], "refused")
                    self.assertIn("check --type", rows[rel][1])
                    self.assertEqual((self.repo / rel).read_text(), released.stdout)

    def test_a_stamped_release_workflow_of_another_type_is_never_replaced(self):
        rel = ".github/workflows/release-please.yml"
        renders = {name: _render(name) for name in ("nextjs", "python", "simple")}
        for source, target in [(a, b) for a in renders for b in renders if a != b]:
            with self.subTest(source=source, target=target):
                # A fresh repository per case: adopt writes the other files.
                self.repo = Path(self._tmp.name) / f"stamped-{source}-{target}"
                self.repo.mkdir()
                self._write(rel, renders[source][rel])
                self._commit_all()
                status, detail = bootstrap.compare_repository(self.repo, renders[target])[rel]
                self.assertEqual(status, "local-modified")
                self.assertIn(bootstrap.stamp_template(renders[source][rel]), detail)
                self.assertIn("check --type", detail)
                rows = {path: action for action, path, _ in bootstrap.adopt_repository(self.repo, renders[target])}
                self.assertEqual(rows[rel], "refused")
                self.assertEqual((self.repo / rel).read_text(), renders[source][rel])
        # The template name is covered by the digest: editing it breaks the stamp.
        gated = renders["python"][rel]
        forged = gated.replace("template=release-please-gated.yml", "template=release-please-simple.yml", 1)
        self.assertFalse(bootstrap.stamp_is_valid(forged, True))

    def test_adopt_adds_the_credentials_check_keeping_older_action_pins(self):
        # A 0.11.1 release workflow, stamped as it shipped, whose Dependabot is
        # behind: the check needs no newer action, so adopt upgrades it as
        # stale and keeps the repository's own pins.
        tools = Path(bootstrap.__file__).parent
        rel = ".github/workflows/release-please.yml"
        older = "@" + "c" * 40 + " # v2.0.0"
        for repo_type, name in (
            ("nextjs", "release-please-nextjs.yml"),
            ("python", "release-please-gated.yml"),
            ("simple", "release-please-simple.yml"),
        ):
            with self.subTest(repo_type=repo_type):
                released = subprocess.run(
                    ["git", "-C", str(tools), "show", f"v0.11.1:templates/{name}"], capture_output=True, text=True,
                )
                if released.returncode:
                    _skip_without_tags(self, released.stderr)
                self.assertNotIn("id: credentials", released.stdout)
                pin = re.search(r"create-github-app-token(@\S+ # \S+)", released.stdout)[1]
                shipped = bootstrap.stamp(released.stdout.replace(pin, older, 1), True, template=name)
                # A fresh repository per case: adopt writes the other files.
                self.repo = Path(self._tmp.name) / f"credentials-{repo_type}"
                self.repo.mkdir()
                files = _render(repo_type)
                self._write(rel, shipped)
                self._commit_all()
                self.assertEqual(bootstrap.compare_repository(self.repo, files)[rel][0], "stale")
                rows = {path: action for action, path, _ in bootstrap.adopt_repository(self.repo, files)}
                self.assertEqual(rows[rel], "updated")
                written = (self.repo / rel).read_text()
                self.assertIn("create-github-app-token" + older, written)
                self.assertTrue(bootstrap.stamp_is_valid(written, True))
                self.assertEqual(bootstrap._unpinned(written), bootstrap._unpinned(files[rel]))
                self.assertIn("id: credentials", written)

    def test_legacy_digest_table_is_reproducible(self):
        with unittest.mock.patch.object(bootstrap, "TEMPLATES_DIR", self._legacy_templates()):
            self.assertEqual(bootstrap.compute_legacy_digests(), self._legacy_docs(bootstrap.LEGACY_TEMPLATE_DIGESTS))

    def test_legacy_workflow_bodies_come_from_every_release_through_their_last_tag(self):
        repo = Path(self._tmp.name) / "legacy-workflows"
        templates = repo / "templates"
        templates.mkdir(parents=True)
        _git(repo, "init", "-q")
        releases = {
            "v0.1.0": "name: release\n# <<DEPLOY_JOB>>\n",
            "v0.7.0": "name: release\non: push\n",
            "v0.8.1": "name: release\non: [push]\n",
            "v0.9.0": "name: release\non: {push: {}}\n",
        }
        for ref, body in releases.items():
            (templates / "release-please-simple.yml").write_text(body, encoding="utf-8")
            _git(repo, "add", "-A")
            _git(repo, "commit", "-q", "-m", ref)
            _git(repo, "tag", ref)
        with unittest.mock.patch.object(bootstrap, "TEMPLATES_DIR", templates):
            table = bootstrap.compute_legacy_digests()
        # v0.1.0's default render left its marker lines empty; v0.9.0 is stamped.
        expected = {bootstrap._digest(body) for body in ("name: release\n", releases["v0.7.0"], releases["v0.8.1"])}
        self.assertEqual(table[".github/workflows/release-please.yml#release-please-simple.yml"], expected)

    def test_validator_flags_a_release_missing_from_the_legacy_table(self):
        templates = self._legacy_templates()
        docs = self._legacy_docs(bootstrap.LEGACY_TEMPLATE_DIGESTS)
        with unittest.mock.patch.object(bootstrap, "TEMPLATES_DIR", templates):
            self.assertEqual(validate_templates.check_legacy_digests(recorded=docs), [])
            runbook = templates / "docs-branch-protection-runbook.md"
            runbook.write_text(runbook.read_text(encoding="utf-8") + "\nA later release.\n", encoding="utf-8")
            _git(templates.parent, "commit", "-q", "-am", "v1.0.0")
            _git(templates.parent, "tag", "v1.0.0")
            # Releases after LEGACY_LAST_TAG ship stamped docs and never join the table.
            self.assertEqual(validate_templates.check_legacy_digests(recorded=docs), [])
            with unittest.mock.patch.object(bootstrap, "LEGACY_LAST_TAG", (1, 0, 0)):
                errors = validate_templates.check_legacy_digests(recorded=docs)
        self.assertTrue(any("LEGACY_TEMPLATE_DIGESTS is stale" in error for error in errors), errors)

    def test_legacy_diff_is_skipped_with_a_notice_without_git_or_tags(self):
        files = _render()
        rel = "docs/branch-protection-runbook.md"
        body = _LEGACY_FIXTURES["sources"]["v0.5.5"]["docs-branch-protection-runbook.md"]
        self._write(rel, body + "\nRepository customization.\n")
        self._commit_all()
        copy = Path(self._tmp.name) / "copy" / "templates"
        copy.mkdir(parents=True)
        tagless = Path(self._tmp.name) / "tagless" / "templates"
        tagless.mkdir(parents=True)
        (tagless / "README.md").write_text("untagged\n")
        _git(tagless.parent, "init", "-q")
        _git(tagless.parent, "add", "-A")
        _git(tagless.parent, "commit", "-q", "-m", "untagged")
        for label, templates in (("non-git copy", copy), ("tagless clone", tagless)):
            with self.subTest(label), unittest.mock.patch.object(bootstrap, "TEMPLATES_DIR", templates):
                errors = io.StringIO()
                with contextlib.redirect_stderr(errors):
                    report = bootstrap.compare_repository(self.repo, files)
                self.assertEqual(report[rel], ("local-modified", None))
                self.assertEqual(len(errors.getvalue().splitlines()), 1, errors.getvalue())
                self.assertIn("skipped the diff against legacy template docs", errors.getvalue())

    def test_unstamped_released_runbooks_are_upgraded(self):
        files = _render()
        rel = "docs/branch-protection-runbook.md"
        for ref in ("v0.5.5", "v0.6.0"):
            with self.subTest(ref=ref):
                body = _LEGACY_FIXTURES["sources"][ref]["docs-branch-protection-runbook.md"]
                self._write(rel, body)
                self._commit_all()
                self.assertEqual(bootstrap.compare_repository(self.repo, files)[rel][0], "stale")
                actions = bootstrap.adopt_repository(self.repo, files)
                self.assertEqual(next(a for a in actions if a[1] == rel)[0], "updated")
                self.assertEqual((self.repo / rel).read_text(), files[rel])

    def test_unstamped_current_docs_are_upgraded(self):
        files = _render("nextjs", screenshots=True)
        rel = bootstrap.SCREENSHOT_REVIEW
        self._write(rel, bootstrap.read_stamp(files[rel])[1])
        self._commit_all()
        self.assertEqual(bootstrap.compare_repository(self.repo, files)[rel][0], "stale")
        actions = bootstrap.adopt_repository(self.repo, files)
        self.assertEqual(next(a for a in actions if a[1] == rel)[0], "updated")
        self.assertEqual((self.repo / rel).read_text(), files[rel])

    def test_customized_legacy_doc_is_refused_and_diff_is_printed(self):
        files = _render()
        rel = "docs/branch-protection-runbook.md"
        body = _LEGACY_FIXTURES["sources"]["v0.5.5"]["docs-branch-protection-runbook.md"]
        mine = body + "\nRepository customization.\n"
        self._write(rel, mine)
        self._commit_all()
        with unittest.mock.patch.object(bootstrap, "TEMPLATES_DIR", self._legacy_templates()):
            report = bootstrap.compare_repository(self.repo, files)
        self.assertEqual(report[rel][0], "local-modified")
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            bootstrap.print_repository_report(self.repo, {"repo_type": "python"}, report)
        self.assertIn(f"--- legacy/{rel}", output.getvalue())
        self.assertIn("+Repository customization.", output.getvalue())
        actions = bootstrap.adopt_repository(self.repo, files)
        self.assertEqual(next(a for a in actions if a[1] == rel)[0], "refused")
        self.assertEqual((self.repo / rel).read_text(), mine)

    def test_stale_skill_is_overwritten_and_then_same(self):
        files = _render()
        rel = ".agents/skills/pull-requests/SKILL.md"
        self._write(rel, bootstrap.stamp("# Older template\n"))
        self._commit_all()
        self.assertEqual(bootstrap.compare_repository(self.repo, files)[rel][0], "stale")
        actions = bootstrap.adopt_repository(self.repo, files)
        self.assertEqual(next(a for a in actions if a[1] == rel)[0], "updated")
        self.assertEqual((self.repo / rel).read_text(), files[rel])
        self.assertEqual(bootstrap.compare_repository(self.repo, files)[rel][0], "same")

    def test_skill_added_to_a_type_is_written_into_an_existing_repository(self):
        # A Next.js repository adopted before public-site-indexing existed: the
        # new skill and its mirror are missing, and its stamped
        # local-validation-nextjs is the older one, which does not point at the
        # new skill. The repository has also customised the workflows it owns
        # and its `## Project specifics`. Adopt writes the first two, updates
        # the third, and leaves the repository-owned files byte for byte.
        files = _render("nextjs")
        bootstrap.adopt_repository(self.repo, files)
        rel, mirror = ".agents/skills/public-site-indexing/SKILL.md", ".claude/skills/public-site-indexing"
        parent = ".agents/skills/local-validation-nextjs/SKILL.md"
        shutil.rmtree(self.repo / Path(rel).parent)
        (self.repo / mirror).unlink()
        pointer = (" For `robots.txt`, the sitemap, `noindex`, or\n"
                   "canonical hostnames, load `public-site-indexing` instead.")
        body = bootstrap.read_stamp(files[parent])[1]
        self.assertIn(pointer, body)
        self._write(parent, bootstrap.stamp(body.replace(pointer, "", 1)))
        owned = {
            ".github/workflows/ci.yml": files[".github/workflows/ci.yml"] + "# Local: also lint the docs.\n",
            ".github/workflows/test.yml": files[".github/workflows/test.yml"] + "# Local: E2E runs on port 4100.\n",
            "AGENTS.md": files["AGENTS.md"] + "\n- Load `local-validation-site` before validating.\n",
        }
        for path, text in owned.items():
            self.assertNotEqual(text, files[path])
            self._write(path, text)
        self._commit_all()
        report = bootstrap.compare_repository(self.repo, files)
        workflows = {path: "differs" for path in owned if path.endswith(".yml")}
        self.assertEqual({path: entry[0] for path, entry in report.items() if entry[0] != "same"},
                         {rel: "missing", mirror: "missing", parent: "stale", **workflows})
        check = subprocess.run(
            [sys.executable, str(Path(bootstrap.__file__)), "--check", str(self.repo), "--type", "nextjs"],
            capture_output=True, text=True,
        )
        self.assertEqual(check.returncode, 1, check.stdout + check.stderr)
        for path in (rel, mirror, parent):
            self.assertIn(path, check.stdout)
        adopt = subprocess.run(
            [sys.executable, str(Path(bootstrap.__file__)), "--adopt", str(self.repo), "--type", "nextjs"],
            capture_output=True, text=True,
        )
        self.assertEqual(adopt.returncode, 0, adopt.stdout + adopt.stderr)
        self.assertEqual((self.repo / rel).read_text(), files[rel])
        self.assertEqual((self.repo / parent).read_text(), files[parent])
        self.assertEqual(os.readlink(self.repo / mirror), "../../.agents/skills/public-site-indexing")
        for path, text in owned.items():
            self.assertEqual((self.repo / path).read_bytes(), text.encode(), path)
        report = bootstrap.compare_repository(self.repo, files)
        self.assertEqual({path: entry[0] for path, entry in report.items() if entry[0] != "same"}, workflows)

    def test_modified_skill_is_refused_even_with_replace_generated(self):
        files = _render()
        rel = ".agents/skills/pull-requests/SKILL.md"
        mine = files[rel] + "\nMy local change.\n"
        self._write(rel, mine)
        self._commit_all()
        self.assertEqual(bootstrap.compare_repository(self.repo, files)[rel][0], "local-modified")
        actions = bootstrap.adopt_repository(self.repo, files, True)
        action = next(a for a in actions if a[1] == rel)
        self.assertEqual(action[0], "refused")
        self.assertIn("repo-owned skill", action[2])
        self.assertEqual((self.repo / rel).read_text(), mine)

    def test_hub_waits_until_the_commit_skill_and_mirror_are_ready(self):
        files = _render("simple")
        skill = ".agents/skills/pull-requests/SKILL.md"
        mirror = ".claude/skills/pull-requests"
        old_commits = dict(bootstrap._agents_sections(_AGENTS_0_11_1_NEXTJS)[1])["## Commits"]
        new_commits = dict(bootstrap._agents_sections(files["AGENTS.md"])[1])["## Commits"]
        ours = "\nKeep our local rules.\n"
        original = files["AGENTS.md"].replace(new_commits, old_commits) + ours
        shared = Path(self._tmp.name) / "shared"
        shared.mkdir()
        (shared / "SKILL.md").write_text("---\nname: pull-requests\n---\n# Local\n")
        for case, existing_hub in itertools.product(("modified", "shared", "mirror"), (True, False)):
            with self.subTest(case=case, existing_hub=existing_hub):
                self.repo = Path(self._tmp.name) / f"{case}-{existing_hub}"
                if existing_hub:
                    self._write("AGENTS.md", original)
                if case == "modified":
                    obstruction = self.repo / skill
                    local_skill = files[skill] + "\nMy edits.\n" if existing_hub else (
                        "---\nname: pull-requests\ndescription: Local\n---\n# Local PR rules\n"
                    )
                    self._write(skill, local_skill)
                else:
                    obstruction = self.repo / (mirror if case == "mirror" else ".agents/skills/custom")
                    obstruction.parent.mkdir(parents=True)
                    obstruction.symlink_to(shared, target_is_directory=True)
                self._commit_all()
                actions = {path: (action, why) for action, path, why in
                           bootstrap.adopt_repository(self.repo, files, replace_generated=existing_hub)}
                blocked = mirror if case == "mirror" else skill
                self.assertEqual(actions[blocked][0], "refused")
                self.assertEqual(actions["AGENTS.md"][0], "refused")
                self.assertIn(blocked, actions["AGENTS.md"][1])
                if existing_hub:
                    self.assertEqual((self.repo / "AGENTS.md").read_bytes(), original.encode())
                    self.assertEqual((self.repo / "CLAUDE.md").read_text(), files["CLAUDE.md"])
                else:
                    self.assertFalse((self.repo / "AGENTS.md").exists())
                    self.assertFalse((self.repo / "CLAUDE.md").exists())
                    self.assertEqual(actions["CLAUDE.md"][0], "refused")
                if case == "modified":
                    self.assertEqual(obstruction.read_bytes(), local_skill.encode())
                else:
                    self.assertEqual(obstruction.readlink(), shared)
                self.assertEqual(actions["README.md"][0], "wrote")
                obstruction.unlink()
                bootstrap.adopt_repository(self.repo, files, True)
                expected = files["AGENTS.md"] + (ours if existing_hub else "")
                self.assertEqual((self.repo / "AGENTS.md").read_text(), expected)
                self.assertEqual((self.repo / "CLAUDE.md").read_text(), files["CLAUDE.md"])
                self.assertEqual((self.repo / skill).read_text(), files[skill])
                self.assertEqual(os.readlink(self.repo / mirror), "../../.agents/skills/pull-requests")
                self.assertEqual(bootstrap.adopt_repository(self.repo, files, True), [])

    def test_partial_hub_waits_for_commit_skill_before_adding_or_replacing_commits(self):
        files = _render("simple")
        skill = ".agents/skills/pull-requests/SKILL.md"
        mirror = ".claude/skills/pull-requests"
        local_rules = "## Project specifics\n\nKeep our local rules.\n"
        for blocked, replace in itertools.product((skill, mirror), (False, True)):
            with self.subTest(blocked=blocked, replace=replace):
                self.repo = Path(self._tmp.name) / f"{Path(blocked).name}-{replace}"
                commits = "## Commits\n\nUse the house style.\n\n" if replace else ""
                original = "# Working in this repo\n\n" + commits + local_rules
                self._write("AGENTS.md", original)
                ignored = files[".gitignore"] + "\n" + blocked + "\n"
                self._write(".gitignore", ignored)
                self._commit_all()

                actions = {path: (action, why) for action, path, why in
                           bootstrap.adopt_repository(self.repo, files, replace)}
                self.assertEqual(actions[blocked][0], "refused")
                self.assertEqual(actions["AGENTS.md"][0], "refused")
                self.assertIn(blocked, actions["AGENTS.md"][1])
                self.assertEqual((self.repo / "AGENTS.md").read_bytes(), original.encode())
                self.assertEqual((self.repo / ".gitignore").read_text(), ignored)
                self.assertFalse(os.path.lexists(self.repo / blocked))
                self.assertFalse(os.path.lexists(self.repo / mirror))
                self.assertEqual(actions["README.md"][0], "wrote")

                self._write(".gitignore", files[".gitignore"])
                bootstrap.adopt_repository(self.repo, files, replace)
                generated, _ = bootstrap._split_project_specifics(files["AGENTS.md"])
                self.assertEqual((self.repo / "AGENTS.md").read_text(), generated + local_rules)
                self.assertEqual((self.repo / skill).read_text(), files[skill])
                self.assertEqual(os.readlink(self.repo / mirror), "../../.agents/skills/pull-requests")
                self.assertEqual(bootstrap.adopt_repository(self.repo, files, replace), [])

    def test_hub_waits_for_each_review_skill_and_mirror_then_adopts_on_retry(self):
        files = _render("simple")
        names = ("fresh-eyes-review", "review-guidelines")
        section = dict(bootstrap._agents_sections(files["AGENTS.md"])[1])["## Definition of done"]
        old_section = "## Definition of done\n\nStop after three rounds of review.\n\n"
        ours = "\nKeep our local rules.  \n"
        original = files["AGENTS.md"].replace(section, old_section, 1) + ours
        gitignore = files[".gitignore"]
        for name, case, existing in itertools.product(names, ("modified", "shadowed", "ignored", "mirror"), (True, False)):
            with self.subTest(skill=name, conflict=case, existing_hub=existing):
                self.repo = Path(self._tmp.name) / f"{name}-{case}-{existing}"
                skill = f".agents/skills/{name}/SKILL.md"
                mirror = f".claude/skills/{name}"
                other, = (other for other in names if other != name)
                other_skill = f".agents/skills/{other}/SKILL.md"
                other_mirror = f".claude/skills/{other}"
                self._write(other_skill, bootstrap.stamp("# Earlier review skill\n"))
                if existing:
                    self._write("AGENTS.md", original)
                blocked = mirror if case == "mirror" else skill
                obstruction = blocked
                if case == "ignored":
                    obstruction = ".gitignore"
                    local = gitignore + "\n" + skill + "\n"
                elif case == "shadowed":
                    obstruction = ".agents/skills/local-review/SKILL.md"
                    local = f"---\nname: {name}\n---\n# Our review rules\n"
                elif case == "modified":
                    local = bootstrap.stamp("# Earlier review skill\n") + "Keep our changes.\n"
                else:
                    local = "Our mirror path.\n"
                self._write(obstruction, local)
                self._commit_all()

                actions = {path: (action, why) for action, path, why in
                           bootstrap.adopt_repository(self.repo, files, replace_generated=True)}
                self.assertEqual(actions[blocked][0], "refused")
                self.assertEqual(actions["AGENTS.md"][0], "refused")
                self.assertIn(blocked, actions["AGENTS.md"][1])
                if existing:
                    self.assertEqual((self.repo / "AGENTS.md").read_bytes(), original.encode())
                    self.assertEqual(actions["CLAUDE.md"][0], "wrote")
                else:
                    self.assertEqual(actions["CLAUDE.md"][0], "refused")
                    self.assertFalse((self.repo / "AGENTS.md").exists())
                    self.assertFalse((self.repo / "CLAUDE.md").exists())
                if case != "mirror":
                    self.assertEqual(actions[mirror][0], "refused")
                    self.assertFalse(os.path.lexists(self.repo / mirror))
                else:
                    self.assertEqual(actions[skill][0], "wrote")
                self.assertEqual((self.repo / obstruction).read_bytes(), local.encode())
                self.assertEqual(actions["README.md"][0], "wrote")
                self.assertEqual(actions[other_skill][0], "updated")
                self.assertEqual((self.repo / other_skill).read_text(), files[other_skill])
                self.assertEqual((self.repo / other_mirror).readlink(), Path(f"../../.agents/skills/{other}"))

                if case == "ignored":
                    self._write(obstruction, gitignore)
                else:
                    (self.repo / obstruction).unlink()
                bootstrap.adopt_repository(self.repo, files, replace_generated=True)
                self.assertEqual((self.repo / "AGENTS.md").read_bytes(),
                                 (files["AGENTS.md"] + (ours if existing else "")).encode())
                self.assertEqual((self.repo / "CLAUDE.md").read_text(), files["CLAUDE.md"])
                self.assertEqual((self.repo / skill).read_text(), files[skill])
                self.assertEqual((self.repo / mirror).readlink(), Path(f"../../.agents/skills/{name}"))
                self.assertEqual(bootstrap.adopt_repository(self.repo, files, replace_generated=True), [])

    def test_partial_hub_waits_only_when_adding_the_missing_review_section(self):
        files = _render("simple")
        section = dict(bootstrap._agents_sections(files["AGENTS.md"])[1])["## Definition of done"]
        other_section = dict(bootstrap._agents_sections(files["AGENTS.md"])[1])["## Commits"]
        skill = ".agents/skills/fresh-eyes-review/SKILL.md"
        self._write(".gitignore", files[".gitignore"] + "\n" + skill + "\n")
        partial = files["AGENTS.md"].replace(section, "", 1)
        self._write("AGENTS.md", partial)
        self._commit_all()

        actions = {path: (action, why) for action, path, why in bootstrap.adopt_repository(self.repo, files)}
        self.assertEqual(actions["AGENTS.md"][0], "refused")
        self.assertIn(skill, actions["AGENTS.md"][1])
        self.assertEqual((self.repo / "AGENTS.md").read_bytes(), partial.encode())

        self._write("AGENTS.md", files["AGENTS.md"].replace(other_section, "", 1))
        self._commit_all()
        actions = {path: action for action, path, _ in bootstrap.adopt_repository(self.repo, files)}
        self.assertEqual(actions[skill], "refused")
        self.assertEqual(actions["AGENTS.md"], "updated")
        self.assertEqual((self.repo / "AGENTS.md").read_text(), files["AGENTS.md"])

    def test_check_reports_review_drift_and_adopt_cli_preserves_existing_hub(self):
        files = _render("simple")
        bootstrap.adopt_repository(self.repo, files)
        skill = ".agents/skills/fresh-eyes-review/SKILL.md"
        mirror = ".claude/skills/review-guidelines"
        section = dict(bootstrap._agents_sections(files["AGENTS.md"])[1])["## Definition of done"]
        original = files["AGENTS.md"].replace(
            section, "## Definition of done\n\nStop after three rounds of review.\n\n", 1
        ) + "\nKeep our own rules.\n"
        local_skill = bootstrap.stamp("# Earlier review skill\n") + "Keep our changes.\n"
        self._write("AGENTS.md", original)
        self._write(skill, local_skill)
        (self.repo / mirror).unlink()
        self._write(mirror, "Our mirror path.\n")
        self._commit_all()

        def snapshot():
            return {path.relative_to(self.repo): ("link", path.readlink()) if path.is_symlink()
                    else ("file", path.read_bytes())
                    for path in self.repo.rglob("*") if ".git" not in path.parts
                    and (path.is_symlink() or path.is_file())}

        before = snapshot()
        args = [sys.executable, str(Path(bootstrap.__file__))]
        target = [str(self.repo), "--type", "simple", "--non-interactive"]
        check = subprocess.run([*args, "--check", *target], capture_output=True, text=True)
        self.assertEqual(check.returncode, 1, check.stdout + check.stderr)
        self.assertRegex(check.stdout, r"local-modified\s+\.agents/skills/fresh-eyes-review/SKILL\.md")
        self.assertRegex(check.stdout, r"differs\s+\.claude/skills/review-guidelines")
        self.assertRegex(check.stdout, r"differs\s+## Definition of done")
        self.assertEqual(snapshot(), before)

        adopt = subprocess.run(
            [*args, "--adopt", *target, "--replace-generated-sections"], capture_output=True, text=True,
        )
        self.assertEqual(adopt.returncode, 1, adopt.stdout + adopt.stderr)
        self.assertRegex(adopt.stdout, r"refused\s+AGENTS\.md")
        self.assertEqual(snapshot(), before)

    def test_unstamped_template_skill_is_shadowed(self):
        files = _render()
        rel = ".agents/skills/pull-requests/SKILL.md"
        mine = bootstrap.read_stamp(files[rel])[1]
        self._write(rel, mine)
        self._commit_all()
        self.assertEqual(bootstrap.compare_repository(self.repo, files)[rel][0], "shadowed")
        actions = bootstrap.adopt_repository(self.repo, files)
        self.assertEqual(next(a for a in actions if a[1] == rel)[0], "refused")
        self.assertEqual((self.repo / rel).read_text(), mine)

    def test_repo_skill_name_collision_is_shadowed_and_blocks_generation(self):
        files = _render()
        rel = ".agents/skills/mine/SKILL.md"
        self._write(rel, '---\nname: "pull-requests"\ndescription: Local\n---\n\n# Ours\n')
        self._commit_all()
        report = bootstrap.compare_repository(self.repo, files)
        self.assertEqual(report[rel][0], "shadowed")
        actions = bootstrap.adopt_repository(self.repo, files)
        self.assertEqual(next(a for a in actions if a[1] == rel)[0], "refused")
        self.assertFalse((self.repo / ".agents/skills/pull-requests/SKILL.md").exists())

    def test_quoted_frontmatter_names_with_comments_still_shadow_template_skills(self):
        files = _render()
        rel = ".agents/skills/mine/SKILL.md"
        for field in ('name: "pull-requests" # local', "name: 'pull-requests' # local",
                      '"name": pull-requests # local', "'name': pull-requests"):
            with self.subTest(field=field):
                self._write(rel, f"---\n{field}\ndescription: Local\n---\n\n# Ours\n")
                report = bootstrap.compare_repository(self.repo, files)
                self.assertEqual(report[rel][0], "shadowed")

    def test_scalar_names_shadow_and_refuse_both_cli_operations(self):
        files = _render("nextjs")
        bootstrap.adopt_repository(self.repo, files)
        rel = ".agents/skills/mine/SKILL.md"
        for scalar, ambiguous in (
            (">2-\n  pull-requests", True), ("|2-\n  pull-requests", True),
            (">-\n  pull-requests", True), ("|-\n  pull-requests", True),
            ("|\n  pull-requests", True), ('"pull-requests', True),
            ('"pull-requests"', False), ("'pull-requests'", False), ("pull-requests", False),
        ):
            with self.subTest(scalar=scalar):
                self._write(rel, f"---\nname: {scalar}\ndescription: Local\n---\n\n# Ours\n")
                report = bootstrap.compare_repository(self.repo, files)
                self.assertEqual(report[rel][0], "shadowed")
                if ambiguous:
                    self.assertEqual(
                        report[rel][1],
                        "frontmatter name could not be read unambiguously; use a plain single-line name",
                    )
                else:
                    self.assertEqual(report[".agents/skills/pull-requests/SKILL.md"][0], "shadowed")
                original = (self.repo / rel).read_bytes()
                for flag in ("--check", "--adopt"):
                    result = subprocess.run(
                        [sys.executable, "-S", str(Path(bootstrap.__file__)), flag, str(self.repo),
                         "--type", "nextjs"], capture_output=True, text=True,
                    )
                    self.assertEqual(result.returncode, 1, result.stdout)
                    row = f"{'shadowed':<{bootstrap.REPORT_STATUS_WIDTH}}" if flag == "--check" else "refused "
                    self.assertIn(f"{row} {rel}", result.stdout)
                    self.assertEqual((self.repo / rel).read_bytes(), original)

    def test_ambiguous_names_are_refused_even_without_a_known_collision(self):
        files = _render()
        rel = ".agents/skills/mine/SKILL.md"
        for field in ("name: >2-\n  unique-local-skill", "name: [unique-local-skill]",
                      "name: mine\nname: other",
                      'name: mine\n"na\\u006de": pull-requests'):
            with self.subTest(field=field):
                self._write(rel, f"---\n{field}\ndescription: Local\n---\n\n# Ours\n")
                report = bootstrap.compare_repository(self.repo, files)
                self.assertEqual(
                    report[rel],
                    ("shadowed", "frontmatter name could not be read unambiguously; use a plain single-line name"),
                )
                actions = bootstrap.adopt_repository(self.repo, files)
                self.assertEqual(next(a for a in actions if a[1] == rel)[0], "refused")

    def test_non_utf8_repo_skill_name_cannot_report_alignment(self):
        files = _render()
        rel = ".agents/skills/mine/SKILL.md"
        path = self.repo / rel
        path.parent.mkdir(parents=True)
        original = b"---\nname: \xff\n---\n"
        path.write_bytes(original)
        report = bootstrap.compare_repository(self.repo, files)
        self.assertEqual(
            report[rel],
            ("shadowed", "frontmatter name could not be read unambiguously; use a plain single-line name"),
        )
        actions = bootstrap.adopt_repository(self.repo, files)
        self.assertEqual(next(a for a in actions if a[1] == rel)[0], "refused")
        self.assertEqual(path.read_bytes(), original)

    def test_stamped_ambiguous_frontmatter_cannot_be_deleted_as_an_orphan(self):
        files = _render()
        bootstrap.adopt_repository(self.repo, files)
        rel = ".agents/skills/mine/SKILL.md"
        for opening in ("\ufeff---\n", "---\r\n"):
            with self.subTest(opening=opening):
                text = bootstrap.stamp(
                    opening + "name: >2-\n  unique-local-skill\ndescription: Local\n---\n\n# Ours\n"
                )
                self.assertTrue(bootstrap.stamp_is_valid(text))
                self._write(rel, text)
                original = (self.repo / rel).read_bytes()
                report = bootstrap.compare_repository(self.repo, files)
                self.assertEqual(
                    report[rel],
                    ("shadowed", "frontmatter name could not be read unambiguously; use a plain single-line name"),
                )
                for flag in ("--check", "--adopt"):
                    result = subprocess.run(
                        [sys.executable, "-S", str(Path(bootstrap.__file__)), flag, str(self.repo),
                         "--type", "python"], capture_output=True, text=True,
                    )
                    self.assertEqual(result.returncode, 1, result.stdout)
                    self.assertEqual((self.repo / rel).read_bytes(), original)

    def test_ignored_owned_paths_are_not_written(self):
        files = _render()
        rel = ".agents/skills/pull-requests/SKILL.md"
        self._write(".gitignore", ".agents/\n.opencode/\n.claude/skills/\n")
        self._commit_all()
        report = bootstrap.compare_repository(self.repo, files)
        self.assertEqual(report[rel][0], "ignored")
        self.assertEqual(report[".opencode/agents/fresh-eyes-reviewer.md"][0], "ignored")
        actions = bootstrap.adopt_repository(self.repo, files)
        self.assertEqual(next(a for a in actions if a[1] == rel)[0], "refused")
        self.assertFalse((self.repo / rel).exists())
        self.assertFalse((self.repo / ".claude/skills/pull-requests").exists())

    def test_ignore_checks_scrub_inherited_repository_context(self):
        files = _render()
        self._write(".gitignore", ".agents/\n")
        self._commit_all()
        other = Path(self._tmp.name) / "other"
        other.mkdir()
        _git(other, "init", "-q")
        overrides = {"GIT_DIR": str(other / ".git"), "GIT_WORK_TREE": str(other)}
        with unittest.mock.patch.dict(os.environ, overrides):
            report = bootstrap.compare_repository(self.repo, files)
        self.assertEqual(report[".agents/skills/pull-requests/SKILL.md"][0], "ignored")

    def test_ignore_negations_allow_generated_content_only(self):
        files = _render()
        self._write(".gitignore", files[".gitignore"])
        self._git_init()
        for rel in bootstrap.template_owned_paths({"repo_type": "python"}):
            self.assertFalse(bootstrap._git_ignored(self.repo, rel), rel)
        for rel in (".agents/cache/state", ".opencode/state", ".claude/worktrees/work"):
            self.assertTrue(bootstrap._git_ignored(self.repo, rel), rel)

    def test_unmodified_orphans_are_deleted_but_modified_orphans_are_refused(self):
        files = _render()
        for base in (".agents/skills/old", ".claude/agents", ".opencode/agents"):
            rel = f"{base}/SKILL.md" if base.startswith(".agents") else f"{base}/old.md"
            self._write(rel, bootstrap.stamp("# Old\n"))
        modified = ".agents/skills/edited/SKILL.md"
        mine = bootstrap.stamp("# Old\n") + "Local edit.\n"
        self._write(modified, mine)
        self._commit_all()
        report = bootstrap.compare_repository(self.repo, files)
        orphans = {rel for rel, (status, _) in report.items() if status == "orphaned"}
        self.assertEqual(len(orphans), 4)
        actions = {rel: action for action, rel, _ in bootstrap.adopt_repository(self.repo, files)}
        for rel in orphans - {modified}:
            self.assertEqual(actions[rel], "deleted")
            self.assertFalse((self.repo / rel).exists())
        self.assertEqual(actions[modified], "refused")
        self.assertEqual((self.repo / modified).read_text(), mine)

    def test_unstamped_repo_skills_are_not_orphans(self):
        files = _render()
        rel = ".agents/skills/mine/SKILL.md"
        self._write(rel, "---\nname: mine\n---\n\n# Mine\n")
        self.assertNotIn(rel, bootstrap.compare_repository(self.repo, files))

    def test_retired_sections_need_opt_in_then_are_dropped(self):
        files = _render()
        title = "## Pull requests (squash-merge + Release Please)"
        retired = title + "\n\n### Standard pull requests\n\nOld policy.\n\n"
        mine = retired + files["AGENTS.md"] + "\nLocal specifics.\n"
        self._write("AGENTS.md", mine)
        self._commit_all()
        rows = bootstrap.compare_agents(files["AGENTS.md"], mine)
        self.assertIn(("retired", title), rows)
        self.assertNotIn(("local", title), rows)
        actions = bootstrap.adopt_repository(self.repo, files)
        self.assertEqual(next(a for a in actions if a[1] == "AGENTS.md")[0], "refused")
        self.assertEqual((self.repo / "AGENTS.md").read_text(), mine)
        actions = bootstrap.adopt_repository(self.repo, files, True)
        self.assertEqual(next(a for a in actions if a[1] == "AGENTS.md")[0], "updated")
        self.assertEqual((self.repo / "AGENTS.md").read_text(), files["AGENTS.md"] + "\nLocal specifics.\n")

    def test_retired_section_text_is_shown_by_check_and_dropped_on_replace(self):
        files = _render()
        title = "## Worktrees, verification copies, and scratch output"
        rule = "LOCAL RULE: never use /tmp here."
        mine = title + "\n\n" + rule + "\n\n" + files["AGENTS.md"]
        self._write("AGENTS.md", mine)
        self._commit_all()
        status, rows = bootstrap.compare_repository(self.repo, files)["AGENTS.md"]
        self.assertIn(("retired", title), rows)
        self.assertFalse([heading for row_status, heading in rows if row_status == "local"], rows)
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            bootstrap.print_repository_report(self.repo, {"repo_type": "python"}, {"AGENTS.md": (status, rows)})
        self.assertIn("notice: retired section contains 1 line of text", output.getvalue())
        self.assertIn(f"          {rule}\n", output.getvalue())
        actions = bootstrap.adopt_repository(self.repo, files, True)
        self.assertEqual(next(a for a in actions if a[1] == "AGENTS.md")[0], "updated")
        self.assertNotIn(rule, (self.repo / "AGENTS.md").read_text())

    def test_real_v055_nextjs_migration_preserves_project_specifics(self):
        self._migrate_real_v055_agents("nextjs")

    def test_real_v055_swift_migration_preserves_project_specifics(self):
        self._migrate_real_v055_agents("swift")

    def test_real_v055_nextjs_without_retired_section_still_migrates(self):
        self._migrate_real_v055_agents("nextjs", omit_retired=True)

    def test_real_v055_swift_without_retired_section_still_migrates(self):
        self._migrate_real_v055_agents("swift", omit_retired=True)

    def test_type_specific_retired_headings_remain_local_in_other_types(self):
        files = _render("python")
        for heading in ("## Local browser-validation constraints", "## Formatting",
                        "## Baseline process"):
            with self.subTest(heading=heading):
                actual = heading + "\n\nRepository policy.\n\n" + files["AGENTS.md"]
                self.assertIn(("local", heading), bootstrap.compare_agents(files["AGENTS.md"], actual))

    def _migrate_real_v055_agents(self, repo_type, omit_retired=False):
        cfg = {"name": "sample", "repo_type": repo_type, "postgres": False,
               "scheme": "My App", "destination": "iphone", "xcodegen": True}
        files = bootstrap.generate_files(cfg)
        original = _LEGACY_FIXTURES["agents"][repo_type]
        retired_title = ("## Local browser-validation constraints" if repo_type == "nextjs"
                         else "## Formatting")
        if omit_retired:
            preamble, sections = bootstrap._agents_sections(original)
            original = preamble + "".join(body for heading, body in sections if heading != retired_title)
        self._write("AGENTS.md", original)
        self._commit_all()
        # v0.5.5 opened `## Project specifics` with template guidance, which the
        # rebuild drops; the rest of the section is kept byte for byte.
        owned_text = bootstrap._split_project_specifics(original)[1]
        self.assertIn("Rules that apply only to this repository", owned_text)
        owned = bootstrap._strip_retired_guidance(owned_text).encode("utf-8")
        rows = bootstrap.compare_agents(files["AGENTS.md"], original)
        self.assertFalse([heading for status, heading in rows if status == "local"], rows)
        self.assertIn(("retired", bootstrap.RETIRED_SPECIFICS_GUIDANCE), rows)
        if omit_retired:
            self.assertNotIn(("retired", retired_title), rows)
        else:
            self.assertIn(("retired", retired_title), rows)
        actions = bootstrap.adopt_repository(self.repo, files, True)
        self.assertNotIn("refused", {action for action, _, _ in actions}, actions)
        self.assertEqual(next(a for a in actions if a[1] == "AGENTS.md")[0], "updated")
        result = (self.repo / "AGENTS.md").read_bytes()
        self.assertTrue(result.endswith(owned))
        self.assertEqual(bootstrap._split_project_specifics(result.decode("utf-8"))[1].encode("utf-8"),
                         owned)
        self.assertEqual(bootstrap.compare_repository(self.repo, files)["AGENTS.md"][0], "same")

    def test_replace_generated_accepts_agents_without_final_newline(self):
        files = _render("simple")
        original = files["AGENTS.md"].replace(
            "## Definition of done\n", "## Definition of done\n\nOlder generated text.\n", 1
        ).rstrip("\n")
        self._write("AGENTS.md", original)
        self._commit_all()
        owned = bootstrap._split_project_specifics(original)[1]
        actions = bootstrap.adopt_repository(self.repo, files, True)
        self.assertEqual(next(a for a in actions if a[1] == "AGENTS.md")[0], "updated")
        generated = bootstrap._split_project_specifics(files["AGENTS.md"])[0]
        self.assertEqual((self.repo / "AGENTS.md").read_text(), generated + owned)

    def test_unknown_subheading_in_retired_section_is_refused(self):
        files = _render()
        title = "## Worktrees, verification copies, and scratch output"
        mine = title + "\n\n### Local policy\n\nKeep.\n\n" + files["AGENTS.md"]
        self._write("AGENTS.md", mine)
        self._commit_all()
        actions = bootstrap.adopt_repository(self.repo, files, True)
        action = next(a for a in actions if a[1] == "AGENTS.md")
        self.assertEqual(action[0], "refused")
        self.assertIn("### Local policy", action[2])
        self.assertEqual((self.repo / "AGENTS.md").read_text(), mine)
        with self.assertRaisesRegex(ValueError, "Local policy"):
            bootstrap.rebuild_agents(files["AGENTS.md"], mine, True)

    def test_mirrors_are_created_relative_and_report_same(self):
        files = _render()
        bootstrap.adopt_repository(self.repo, files)
        for rel, target in bootstrap.generate_links({"repo_type": "python"}).items():
            self.assertEqual(os.readlink(self.repo / rel), target)
            self.assertEqual((self.repo / rel / "SKILL.md").read_text(),
                             files[f".agents/skills/{Path(rel).name}/SKILL.md"])
            self.assertEqual(bootstrap.compare_repository(self.repo, files)[rel][0], "same")

    def test_wrong_mirror_targets_and_regular_files_are_refused(self):
        files = _render()
        regular = ".claude/skills/pull-requests"
        wrong = ".claude/skills/delegation"
        self._write(regular, "Keep me.\n")
        (self.repo / wrong).symlink_to("../../outside")
        report = bootstrap.compare_repository(self.repo, files)
        self.assertEqual(report[regular][0], "differs")
        self.assertEqual(report[wrong][0], "differs")
        actions = {rel: action for action, rel, _ in bootstrap.adopt_repository(self.repo, files)}
        self.assertEqual(actions[regular], "refused")
        self.assertEqual(actions[wrong], "refused")
        self.assertEqual((self.repo / regular).read_text(), "Keep me.\n")
        self.assertEqual(os.readlink(self.repo / wrong), "../../outside")

    def test_mirror_parent_symlink_is_refused(self):
        files = _render()
        outside = Path(self._tmp.name) / "outside"
        outside.mkdir()
        (self.repo / ".claude").mkdir()
        (self.repo / ".claude/skills").symlink_to(outside)
        actions = {rel: action for action, rel, _ in bootstrap.adopt_repository(self.repo, files)}
        self.assertEqual(actions[".claude/skills/pull-requests"], "refused")
        self.assertEqual(list(outside.iterdir()), [])

    def test_stale_owned_file_requires_tracked_clean_lf_utf8(self):
        files = _render()
        rel = "docs/branch-protection-runbook.md"
        variants = [
            bootstrap.stamp("# Old\r\n").encode(),
            bootstrap.stamp("# Old").encode(),
            bootstrap.stamp("# Old\n").encode() + b"\xff\n",
        ]
        for raw in variants:
            with self.subTest(raw=raw):
                path = self.repo / rel
                path.parent.mkdir(exist_ok=True)
                path.write_bytes(raw)
                self._commit_all()
                actions = bootstrap.adopt_repository(self.repo, files)
                self.assertEqual(next(a for a in actions if a[1] == rel)[0], "refused")
                self.assertEqual(path.read_bytes(), raw)
        self._write(rel, bootstrap.stamp("# Uncommitted\n"))
        actions = bootstrap.adopt_repository(self.repo, files)
        self.assertEqual(next(a for a in actions if a[1] == rel)[0], "refused")
        (self.repo / rel).unlink()
        _git(self.repo, "add", "-A")
        _git(self.repo, "commit", "-q", "-m", "delete")
        self._write(rel, bootstrap.stamp("# Untracked\n"))
        actions = bootstrap.adopt_repository(self.repo, files)
        self.assertEqual(next(a for a in actions if a[1] == rel)[0], "refused")

    def test_stale_scan_does_not_overwrite_a_new_local_edit(self):
        files = _render()
        rel = "docs/branch-protection-runbook.md"
        self._write(rel, bootstrap.stamp("# Old\n"))
        self._commit_all()
        report = bootstrap.compare_repository(self.repo, files)
        mine = (self.repo / rel).read_text() + "Changed after scan.\n"
        self._write(rel, mine)
        self._commit_all()
        with unittest.mock.patch.object(bootstrap, "compare_repository", return_value=report):
            actions = bootstrap.adopt_repository(self.repo, files)
        self.assertEqual(next(a for a in actions if a[1] == rel)[0], "refused")
        self.assertEqual((self.repo / rel).read_text(), mine)

    def test_stale_rewrite_refuses_a_concurrent_edit_after_anchored_read(self):
        files = _render()
        rel = "docs/branch-protection-runbook.md"
        old = bootstrap.stamp("# Old\n")
        self._write(rel, old)
        self._commit_all()
        create = bootstrap._create_anchored
        mine = old + "Concurrent edit.\n"

        def edit_then_create(parent, name, text, exact_mode=None):
            (self.repo / rel).write_text(mine)
            create(parent, name, text, exact_mode)

        with unittest.mock.patch.object(bootstrap, "_create_anchored", edit_then_create):
            actions = bootstrap.adopt_repository(self.repo, {rel: files[rel]})
        self.assertEqual(actions[0][0], "refused")
        self.assertEqual((self.repo / rel).read_text(), mine)
        self.assertEqual(list((self.repo / "docs").glob("*.tmp")), [])

    def test_modified_orphan_after_scan_is_not_deleted(self):
        files = _render()
        rel = ".agents/skills/old/SKILL.md"
        old = bootstrap.stamp("# Old\n")
        self._write(rel, old)
        self._commit_all()
        report = bootstrap.compare_repository(self.repo, files)
        mine = old + "Concurrent edit.\n"
        self._write(rel, mine)
        with unittest.mock.patch.object(bootstrap, "compare_repository", return_value=report):
            actions = bootstrap.adopt_repository(self.repo, files)
        self.assertEqual(next(a for a in actions if a[1] == rel)[0], "refused")
        self.assertEqual((self.repo / rel).read_text(), mine)

    def test_index_flags_that_hide_edits_count_as_uncommitted(self):
        files = _render()
        original = self._agents_missing_a_section(files)
        edited = original.replace("## Branches\n\n", "## Branches\n\nUncommitted local rule.\n\n", 1)
        self.assertNotEqual(edited, original)
        for flag in ("--skip-worktree", "--assume-unchanged"):
            with self.subTest(flag=flag):
                self.repo = Path(self._tmp.name) / flag.strip("-")
                self.repo.mkdir()
                self._write("AGENTS.md", original)
                self._commit_all()
                _git(self.repo, "update-index", flag, "AGENTS.md")
                self._write("AGENTS.md", edited)
                actions = {
                    rel: action
                    for action, rel, _ in bootstrap.adopt_repository(
                        self.repo, files, True, confirm=lambda sections: True
                    )
                }
                self.assertEqual(actions["AGENTS.md"], "refused")
                self.assertEqual((self.repo / "AGENTS.md").read_text(), edited)

    def test_orphan_with_a_staged_edit_is_not_deleted(self):
        files = _render()
        rel = ".claude/agents/retired.md"
        old = bootstrap.stamp("# Retired\n")
        self._write(rel, old)
        self._commit_all()
        self._write(rel, "# Local edit staged in the index\n")
        _git(self.repo, "add", rel)
        self._write(rel, old)
        actions = {rel: action for action, rel, _ in bootstrap.adopt_repository(self.repo, files)}
        self.assertEqual(actions[rel], "refused")
        self.assertEqual((self.repo / rel).read_text(), old)

    def test_orphan_with_a_staged_removal_is_not_deleted(self):
        files = _render()
        rel = ".claude/agents/retired.md"
        old = bootstrap.stamp("# Retired\n")
        self._write(rel, old)
        self._commit_all()
        _git(self.repo, "rm", "-q", "--cached", rel)
        actions = {rel: action for action, rel, _ in bootstrap.adopt_repository(self.repo, files)}
        self.assertEqual(actions[rel], "refused")
        self.assertEqual((self.repo / rel).read_text(), old)

    def test_hidden_edit_is_found_for_a_name_that_looks_like_a_pathspec(self):
        files = _render()
        rel = ".claude/agents/x*.md"
        self._write(rel, bootstrap.stamp("# Retired\n"))
        self._write(".claude/agents/x!.md", "Repository-owned agent.\n")
        self._commit_all()
        _git(self.repo, "update-index", "--skip-worktree", rel)
        hidden = bootstrap.stamp("# Retired, edited locally\n")
        self._write(rel, hidden)
        actions = {rel: action for action, rel, _ in bootstrap.adopt_repository(self.repo, files)}
        self.assertEqual(actions[rel], "refused")
        self.assertEqual((self.repo / rel).read_text(), hidden)

    def test_wildcard_orphan_is_judged_without_its_dirty_sibling(self):
        files = _render()
        rel = ".claude/agents/x*.md"
        sibling = ".claude/agents/x!.md"
        self._write(rel, bootstrap.stamp("# Retired\n"))
        self._write(sibling, "Repository-owned agent.\n")
        self._commit_all()
        self._write(sibling, "Repository-owned agent, edited.\n")
        actions = {rel: action for action, rel, _ in bootstrap.adopt_repository(self.repo, files)}
        self.assertEqual(actions[rel], "deleted")
        self.assertEqual((self.repo / sibling).read_text(), "Repository-owned agent, edited.\n")

    def test_orphan_is_not_deleted_when_git_cannot_read_the_repository(self):
        files = _render()
        rel = ".claude/agents/retired.md"
        old = bootstrap.stamp("# Retired\n")
        self._write(rel, old)
        self._commit_all()
        self._write(rel, "# Local edit staged in the index\n")
        _git(self.repo, "add", rel)
        self._write(rel, old)
        # Git's ownership check refuses the repository; isolate it from any
        # safe.directory the machine's own config might set.
        refused_by_git = {
            "GIT_TEST_ASSUME_DIFFERENT_OWNER": "1",
            "GIT_CONFIG_GLOBAL": os.devnull,
            "GIT_CONFIG_NOSYSTEM": "1",
        }
        with unittest.mock.patch.dict(os.environ, refused_by_git):
            probe = subprocess.run(["git", "-C", str(self.repo), "status"], capture_output=True)
            self.assertNotEqual(probe.returncode, 0, "git did not apply its ownership check")
            actions = {rel: action for action, rel, _ in bootstrap.adopt_repository(self.repo, files)}
        self.assertEqual(actions[rel], "refused")
        self.assertEqual((self.repo / rel).read_text(), old)

    def test_git_state_is_unknown_when_git_cannot_run(self):
        self._git_init()
        outside = Path(self._tmp.name) / "not-a-repo"
        outside.mkdir()
        with unittest.mock.patch.object(bootstrap.subprocess, "run", side_effect=FileNotFoundError("git")):
            self.assertEqual(bootstrap._git_file_state(self.repo, "README.md"), "dirty")
            self.assertEqual(bootstrap._git_file_state(outside, "README.md"), "untracked")

    def test_case_differing_hard_links_are_separate_entries(self):
        (self.repo / "case-probe").write_text("")
        if (self.repo / "CASE-PROBE").exists():
            self.skipTest("needs a case-sensitive filesystem")
        (self.repo / "case-probe").unlink()
        files = _render()
        canonical = ".claude/agents/fresh-eyes-reviewer.md"
        twin = ".claude/agents/FRESH-EYES-REVIEWER.md"
        self._write(canonical, files[canonical])
        os.link(self.repo / canonical, self.repo / twin)
        self._commit_all()
        self.assertEqual(bootstrap.compare_repository(self.repo, files)[twin][0], "orphaned")
        actions = {rel: action for action, rel, _ in bootstrap.adopt_repository(self.repo, files)}
        self.assertEqual(actions[twin], "deleted")
        self.assertEqual((self.repo / canonical).read_text(), files[canonical])

    def test_case_only_rename_of_a_live_file_is_not_deleted(self):
        (self.repo / "case-probe").write_text("")
        if not (self.repo / "CASE-PROBE").exists():
            self.skipTest("needs a case-insensitive filesystem")
        (self.repo / "case-probe").unlink()
        files = _render()
        renames = {
            ".claude/agents/fresh-eyes-reviewer.md": ".claude/agents/FRESH-EYES-REVIEWER.md",
            ".agents/skills/pull-requests/SKILL.md": ".agents/skills/pull-requests/skill.md",
        }
        for canonical in renames:
            self._write(canonical, files[canonical])
        self._commit_all()
        for canonical, alias in renames.items():
            _git(self.repo, "mv", canonical, alias)
        _git(self.repo, "commit", "-q", "-m", "rename by case")
        # A directory renamed by case aliases every file below it.
        skill = ".agents/skills/worktrees-and-scratch/SKILL.md"
        self._write(skill, files[skill])
        self._commit_all()
        os.rename(self.repo / Path(skill).parent, self.repo / ".agents/skills/Worktrees-And-Scratch")
        renames[skill] = ".agents/skills/Worktrees-And-Scratch/SKILL.md"
        report = bootstrap.compare_repository(self.repo, files)
        actions = {rel: (action, detail) for action, rel, detail in bootstrap.adopt_repository(self.repo, files)}
        for canonical, alias in renames.items():
            with self.subTest(alias=alias):
                self.assertEqual(report[alias][0], "shadowed")
                self.assertEqual(actions[alias][0], "refused")
                self.assertIn(canonical, actions[alias][1])
                self.assertEqual((self.repo / canonical).read_text(), files[canonical])

    def test_ignored_orphan_is_refused_and_not_deleted(self):
        files = _render()
        rel = ".agents/skills/old/SKILL.md"
        old = bootstrap.stamp("# Old\n")
        self._write(rel, old)
        self._write(".gitignore", ".agents/skills/old/\n")
        self._commit_all()
        self.assertEqual(bootstrap.compare_repository(self.repo, files)[rel][0], "ignored")
        actions = bootstrap.adopt_repository(self.repo, files)
        self.assertEqual(next(a for a in actions if a[1] == rel)[0], "refused")
        self.assertEqual((self.repo / rel).read_text(), old)

    def test_orphan_ignore_rule_added_after_scan_prevents_deletion(self):
        files = _render()
        rel = ".agents/skills/old/SKILL.md"
        old = bootstrap.stamp("# Old\n")
        self._write(rel, old)
        self._git_init()
        report = bootstrap.compare_repository(self.repo, files)
        self.assertEqual(report[rel][0], "orphaned")
        self._write(".gitignore", ".agents/skills/old/\n")
        with unittest.mock.patch.object(bootstrap, "compare_repository", return_value=report):
            actions = bootstrap.adopt_repository(self.repo, files)
        self.assertEqual(next(a for a in actions if a[1] == rel)[0], "refused")
        self.assertEqual((self.repo / rel).read_text(), old)

    def test_duplicate_stamped_orphan_is_refused_instead_of_hidden(self):
        files = _render()
        rel = ".agents/skills/old/SKILL.md"
        old = bootstrap.stamp("# Old\n")
        mine = old.splitlines(keepends=True)[0] + old
        self._write(rel, mine)
        self._commit_all()
        self.assertEqual(bootstrap.compare_repository(self.repo, files)[rel][0], "orphaned")
        actions = bootstrap.adopt_repository(self.repo, files)
        self.assertEqual(next(a for a in actions if a[1] == rel)[0], "refused")
        self.assertEqual((self.repo / rel).read_text(), mine)

    def test_missing_mirror_created_after_scan_is_never_replaced(self):
        files = _render()
        rel = ".claude/skills/pull-requests"
        report = bootstrap.compare_repository(self.repo, files)
        self._write(rel, "Created after scan.\n")
        with unittest.mock.patch.object(bootstrap, "compare_repository", return_value=report):
            actions = bootstrap.adopt_repository(self.repo, files)
        self.assertEqual(next(a for a in actions if a[1] == rel)[0], "refused")
        self.assertEqual((self.repo / rel).read_text(), "Created after scan.\n")

    def test_declared_mirror_exemption_never_applies_to_ancestor_components(self):
        files = _render()
        bootstrap.adopt_repository(self.repo, files)
        links = bootstrap._links_for_files(files)
        rel = ".claude/skills/pull-requests"
        self.assertFalse(bootstrap._symlink_in_path(self.repo, rel, links))
        self.assertTrue(bootstrap._symlink_in_path(self.repo, rel + "/SKILL.md", links))

    def test_missing_skill_parent_swapped_after_scan_is_refused(self):
        files = _render()
        rel = ".agents/skills/pull-requests/SKILL.md"
        report = bootstrap.compare_repository(self.repo, files)
        outside = Path(self._tmp.name) / "outside"
        outside.mkdir()
        (self.repo / ".agents").symlink_to(outside)
        with unittest.mock.patch.object(bootstrap, "compare_repository", return_value=report):
            actions = bootstrap.adopt_repository(self.repo, files)
        self.assertEqual(next(a for a in actions if a[1] == rel)[0], "refused")
        self.assertEqual(list(outside.iterdir()), [])

    def test_new_ignore_rule_after_scan_prevents_missing_skill_creation(self):
        files = _render()
        rel = ".agents/skills/pull-requests/SKILL.md"
        self._git_init()
        report = bootstrap.compare_repository(self.repo, files)
        self._write(".gitignore", ".agents/\n")
        with unittest.mock.patch.object(bootstrap, "compare_repository", return_value=report):
            actions = bootstrap.adopt_repository(self.repo, files)
        self.assertEqual(next(a for a in actions if a[1] == rel)[0], "refused")
        self.assertFalse((self.repo / rel).exists())

    def test_staged_owned_changes_are_not_overwritten(self):
        files = _render()
        rel = "docs/branch-protection-runbook.md"
        self._write(rel, bootstrap.stamp("# Old\n"))
        self._commit_all()
        mine = bootstrap.stamp("# Staged\n")
        self._write(rel, mine)
        _git(self.repo, "add", "--", rel)
        actions = bootstrap.adopt_repository(self.repo, files)
        self.assertEqual(next(a for a in actions if a[1] == rel)[0], "refused")
        self.assertEqual((self.repo / rel).read_text(), mine)

    def test_large_agents_warns_without_changing_alignment(self):
        files = _render()
        bootstrap.adopt_repository(self.repo, files)
        self._write("AGENTS.md", files["AGENTS.md"] + "\n" + "x" * 20_000 + "\n")
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            aligned = bootstrap.print_repository_report(
                self.repo, {"repo_type": "python"}, bootstrap.compare_repository(self.repo, files)
            )
        size = (self.repo / "AGENTS.md").stat().st_size
        self.assertIn(f"warn AGENTS.md total {size} B > 20000 B", output.getvalue())
        self.assertTrue(aligned)
        result = subprocess.run(
            [sys.executable, str(Path(bootstrap.__file__)), "--check", str(self.repo), "--type", "python"],
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_create_and_push_materializes_all_declared_mirrors(self):
        files = _render()
        cfg = {"name": "sample", "repo_type": "python", "owner": "owner",
               "private": True, "repo_dir": self.repo}
        calls = []

        def run(command, **kwargs):
            calls.append(command)

        with unittest.mock.patch.object(bootstrap, "_run", run):
            bootstrap.create_and_push(cfg, files)
        for rel, target in bootstrap.generate_links(cfg).items():
            self.assertTrue((self.repo / rel).is_symlink())
            self.assertEqual(os.readlink(self.repo / rel), target)
        self.assertTrue(cfg["files_pushed"])
        self.assertEqual(calls[-1][:4], ["git", "-C", str(self.repo), "push"])

    def test_check_without_git_explains_instead_of_crashing(self):
        empty = Path(self._tmp.name) / "no-tools"
        empty.mkdir()
        for mode in ("--check", "--adopt"):
            with self.subTest(mode):
                result = subprocess.run(
                    [sys.executable, str(Path(bootstrap.__file__)), mode, str(self.repo), "--type", "python"],
                    capture_output=True, text=True, env={**os.environ, "PATH": str(empty)},
                )
                self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
                self.assertIn("git not found", result.stderr)
                self.assertNotIn("Traceback", result.stderr)

    def test_create_and_push_clones_to_an_absolute_path(self):
        # A relative --name starting with "-" must not reach gh as a flag.
        files = _render()
        # Reached through a symbolic link, as macOS reaches its temporary
        # directory (/var is a link to /private/var): the working directory
        # the clone path is built from is the resolved one.
        link = Path(self._tmp.name) / "link"
        link.symlink_to(self.repo, target_is_directory=True)
        cwd = os.getcwd()
        os.chdir(link)
        self.addCleanup(os.chdir, cwd)
        cfg = {"name": "app", "repo_type": "python", "owner": "owner",
               "private": True, "repo_dir": Path("-x/app")}
        calls = []
        with unittest.mock.patch.object(bootstrap, "_run", lambda command, **kwargs: calls.append(command)):
            bootstrap.create_and_push(cfg, files)
        clone = next(command for command in calls if command[:3] == ["gh", "repo", "clone"])
        self.assertTrue(Path(clone[4]).is_absolute(), clone)
        self.assertEqual(Path(clone[4]).resolve(), (link / "-x/app").resolve())

    def test_create_and_push_refuses_before_creating_without_anchored_symlinks(self):
        files = _render()
        cfg = {"name": "sample", "repo_type": "python", "owner": "owner",
               "private": True, "repo_dir": self.repo}
        calls = []
        stderr = io.StringIO()
        with unittest.mock.patch.object(bootstrap, "_run", lambda command, **kwargs: calls.append(command)), \
                unittest.mock.patch.object(bootstrap, "_ANCHORED_WRITES", False), \
                contextlib.redirect_stderr(stderr), self.assertRaises(SystemExit):
            bootstrap.create_and_push(cfg, files)
        self.assertIn("cannot create anchored symlinks", stderr.getvalue())
        self.assertEqual(calls, [])
        self.assertNotIn("repo_created", cfg)
        self.assertEqual(list(self.repo.iterdir()), [])

    def test_dry_run_prints_links_without_writing(self):
        files = _render()
        cfg = {"name": "sample", "repo_type": "python", "owner": "owner",
               "private": True, "repo_dir": self.repo}
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            bootstrap.print_dry_run(cfg, files)
        for rel, target in bootstrap.generate_links(cfg).items():
            self.assertIn(f"{rel} -> {target}", output.getvalue())
        self.assertEqual(list(self.repo.iterdir()), [])


class ManagedBlockTests(unittest.TestCase):
    """--adopt keeps one block of each repository-owned ignore file in step."""

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.repo = Path(self._tmp.name) / "sample"
        self.repo.mkdir()
        self.files = _render("nextjs")
        self.block = {
            rel: bootstrap._split_managed_block(self.files[rel])[1] for rel in bootstrap.MANAGED_BLOCK_FILES
        }

    def _commit(self, **texts):
        for rel, text in texts.items():
            (self.repo / rel).write_text(text)
        _git(self.repo, "init", "-q")
        _git(self.repo, "add", "-A")
        _git(self.repo, "commit", "-q", "--allow-empty", "-m", "files")

    def _adopt(self, rel):
        return next((
            (action, detail) for action, path, detail in bootstrap.adopt_repository(self.repo, self.files)
            if path == rel
        ), None)

    def _read(self, rel):
        return (self.repo / rel).read_text()

    def test_render_ends_each_ignore_file_with_its_block(self):
        for rel in bootstrap.MANAGED_BLOCK_FILES:
            self.assertTrue(self.files[rel].endswith(self.block[rel]), rel)
        self.assertIn(".playwright-cli/", bootstrap._ignore_entries(self.block[".gitignore"]))
        self.assertEqual(
            set(bootstrap._ignore_entries(self.block[".prettierignore"])), set(bootstrap.TEMPLATE_OWNED_WORKFLOWS)
        )

    def test_missing_wrangler_secrets_rule_is_reported_not_written(self):
        gitignore = self.files[".gitignore"].replace(".dev.vars*\n", "", 1)
        self._commit(**{".gitignore": gitignore})
        report = bootstrap.compare_repository(self.repo, self.files)
        self.assertEqual(report[".gitignore"][0], "differs")
        self.assertEqual(report[".gitignore"][1]["missing"], [".dev.vars*"])
        action, detail = self._adopt(".gitignore")
        self.assertEqual(action, "kept")
        self.assertIn("add these missing entries by hand", detail)
        self.assertIn(".dev.vars*", detail)
        self.assertEqual(self._read(".gitignore"), gitignore)

    def test_missing_block_is_appended_and_the_file_then_reads_same(self):
        gitignore = bootstrap._split_managed_block(self.files[".gitignore"])[0].rstrip("\n") + "\n"
        self._commit(**{".gitignore": gitignore})
        report = bootstrap.compare_repository(self.repo, self.files)
        self.assertEqual(report[".gitignore"], ("differs", {"block": "absent", "reason": None, "by_hand": None, "missing": []}))
        self.assertEqual(self._adopt(".gitignore"), ("updated", "managed block added"))
        self.assertEqual(self._read(".gitignore"), gitignore + "\n" + self.block[".gitignore"])
        _git(self.repo, "commit", "-q", "-am", "block")
        self.assertEqual(bootstrap.compare_repository(self.repo, self.files)[".gitignore"], ("same", None))
        self.assertIsNone(self._adopt(".gitignore"))

    def test_file_without_final_newline_gets_one_before_the_block(self):
        self._commit(**{".gitignore": "node_modules/"})
        self._adopt(".gitignore")
        self.assertTrue(self._read(".gitignore").startswith("node_modules/\n\n" + bootstrap.MANAGED_BLOCK_BEGIN))

    def test_outdated_block_is_replaced_in_place_and_the_rest_is_kept(self):
        old_block = "\n".join([bootstrap.MANAGED_BLOCK_BEGIN, ".old-tool/", bootstrap.MANAGED_BLOCK_END, ""])
        self._commit(**{".gitignore": "mine/\n" + old_block + "also-mine/\n"})
        self.assertEqual(self._adopt(".gitignore")[0], "updated")
        self.assertEqual(self._read(".gitignore"), "mine/\n" + self.block[".gitignore"] + "also-mine/\n")

    def test_lines_already_listed_outside_the_block_are_named(self):
        self._commit(**{".gitignore": ".playwright-cli/\n"})
        action, detail = self._adopt(".gitignore")
        self.assertEqual(action, "updated")
        self.assertIn("also listed outside the managed block, so those lines can go: .playwright-cli/", detail)
        self.assertTrue(self._read(".gitignore").startswith(".playwright-cli/\n\n"))

    def test_negation_at_or_under_a_block_entry_leaves_the_block_to_a_person(self):
        for rule in ("!.playwright-cli/keep.txt", "!.Playwright-MCP", "!.playwright-*", "!docs/**", "!a\\ b",
                     "!.playwright-[[:alpha:]]cp/"):
            with self.subTest(rule=rule):
                text = "*.txt\n" + rule + "\n"
                self._commit(**{".gitignore": text})
                action, detail = self._adopt(".gitignore")
                self.assertEqual(action, "kept")
                self.assertIn("add the managed block by hand, where these `!` rules allow: " + rule, detail)
                self.assertEqual(self._read(".gitignore"), text)

    def test_negation_of_an_unrelated_or_parent_path_does_not_block(self):
        self._commit(**{".gitignore": "*.env*\n!.env.example\n!build/\n"})
        self.assertEqual(self._adopt(".gitignore")[0], "updated")

    def test_negation_naming_no_entry_loses_nothing_to_the_block_order(self):
        # Git never re-includes a path under an excluded directory, so the
        # appended block hides what it would hide written first.
        rules = "*.txt\n!keep.txt\n"
        self._commit(**{".gitignore": rules})
        self.assertEqual(self._adopt(".gitignore")[0], "updated")
        appended = self._read(".gitignore")
        for text in (appended, self.block[".gitignore"] + rules):
            with self.subTest(first=text.startswith(bootstrap.MANAGED_BLOCK_BEGIN)):
                (self.repo / ".gitignore").write_text(text, encoding="utf-8")
                result = subprocess.run(
                    ["git", "-C", str(self.repo), "check-ignore", "--no-index",
                     ".playwright-cli/keep.txt", "keep.txt"],
                    capture_output=True, text=True, check=False,
                )
                self.assertEqual(result.stdout.split(), [".playwright-cli/keep.txt"], result.stderr)

    def test_malformed_markers_are_refused(self):
        for text in (
            bootstrap.MANAGED_BLOCK_BEGIN + "\n.x/\n",
            bootstrap.MANAGED_BLOCK_END + "\n" + bootstrap.MANAGED_BLOCK_BEGIN + "\n",
            self.block[".gitignore"] * 2,
        ):
            with self.subTest(text=text):
                self._commit(**{".gitignore": text})
                report = bootstrap.compare_repository(self.repo, self.files)[".gitignore"]
                self.assertEqual(report[1]["block"], "malformed")
                action, detail = self._adopt(".gitignore")
                self.assertEqual(action, "refused")
                self.assertIn("do not form one begin and one end line", detail)
                self.assertEqual(self._read(".gitignore"), text)

    def test_uncommitted_or_crlf_file_is_not_rewritten(self):
        self._commit(**{".gitignore": "node_modules/\n"})
        (self.repo / ".gitignore").write_text("node_modules/\ndist/\n")
        self.assertEqual(self._adopt(".gitignore")[0], "refused")
        self.assertEqual(self._read(".gitignore"), "node_modules/\ndist/\n")
        (self.repo / ".gitignore").write_bytes(b"node_modules/\r\n")
        _git(self.repo, "commit", "-q", "-am", "crlf")
        self.assertEqual(self._adopt(".gitignore"), ("kept", "not LF-terminated UTF-8 text; add the managed block by hand"))
        self.assertEqual((self.repo / ".gitignore").read_bytes(), b"node_modules/\r\n")

    def test_prettierignore_gets_its_block_and_keeps_its_own_lines(self):
        self._commit(**{".prettierignore": "node_modules/\n.github/workflows/release-please.yml\n"})
        action, detail = self._adopt(".prettierignore")
        self.assertEqual(action, "updated")
        self.assertIn(".github/workflows/release-please.yml", detail)
        self.assertEqual(
            self._read(".prettierignore"),
            "node_modules/\n.github/workflows/release-please.yml\n\n" + self.block[".prettierignore"],
        )
        _git(self.repo, "commit", "-q", "-am", "block")
        action, detail = self._adopt(".prettierignore")
        self.assertEqual(action, "kept")
        self.assertIn("add these missing entries by hand, where the repository's own rules allow: .next/", detail)
        self.assertNotIn("also listed", detail)

    def test_prettierignore_with_its_own_rules_and_every_template_entry_reads_same(self):
        before, block, after = bootstrap._split_managed_block(self.files[".prettierignore"])
        self._commit(**{".prettierignore": "coverage/\n" + before + "dist/\n" + block + after})
        self.assertEqual(bootstrap.compare_repository(self.repo, self.files)[".prettierignore"], ("same", None))

    def test_negation_after_an_existing_block_does_not_hold_it_back(self):
        outdated = bootstrap.MANAGED_BLOCK_BEGIN + "\n.old/\n" + bootstrap.MANAGED_BLOCK_END + "\n"
        self._commit(**{".gitignore": "mine/\n" + outdated + "!.playwright-cli/notes.md\n"})
        action, detail = self._adopt(".gitignore")
        self.assertEqual(action, "updated")
        self.assertTrue(detail.startswith("managed block brought up to date"), detail)
        self.assertEqual(self._read(".gitignore"), "mine/\n" + self.block[".gitignore"] + "!.playwright-cli/notes.md\n")

    def test_a_copy_after_a_later_negation_is_not_called_redundant(self):
        outdated = bootstrap.MANAGED_BLOCK_BEGIN + "\n.old/\n" + bootstrap.MANAGED_BLOCK_END + "\n"
        self._commit(**{".gitignore": ".playwright-cli/\n" + outdated + "!.playwright-mcp/\n.playwright-mcp/\n"})
        action, detail = self._adopt(".gitignore")
        self.assertEqual(action, "updated")
        self.assertIn("so those lines can go: .playwright-cli/", detail)
        self.assertNotIn(".playwright-mcp/", detail)

    def test_negation_before_an_existing_block_is_named_for_an_update_by_hand(self):
        outdated = bootstrap.MANAGED_BLOCK_BEGIN + "\n.old/\n" + bootstrap.MANAGED_BLOCK_END + "\n"
        text = "!.playwright-cli/notes.md\n" + outdated
        self._commit(**{".gitignore": text})
        action, detail = self._adopt(".gitignore")
        self.assertEqual(action, "kept")
        self.assertIn("update the managed block by hand, where these `!` rules allow: !.playwright-cli/notes.md", detail)
        self.assertEqual(self._read(".gitignore"), text)

    def test_byte_order_mark_and_caret_brackets_are_judged_like_git(self):
        for text, rule in (
            ("\ufeff!.playwright-cli/keep.txt\n", "!.playwright-cli/keep.txt"),
            (".playwright-mcp/*\n!.playwright-[^x]cp/keep.txt\n", "!.playwright-[^x]cp/keep.txt"),
        ):
            with self.subTest(rule=rule):
                self._commit(**{".gitignore": text})
                action, detail = self._adopt(".gitignore")
                self.assertEqual(action, "kept")
                self.assertIn("where these `!` rules allow: " + rule, detail)

    def test_check_says_a_crlf_file_needs_the_block_by_hand(self):
        (self.repo / ".gitignore").write_bytes(b"node_modules/\r\n")
        self._commit()
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            bootstrap.print_repository_report(
                self.repo, {"repo_type": "nextjs"}, bootstrap.compare_repository(self.repo, self.files)
            )
        self.assertIn("managed block: missing; not LF-terminated UTF-8 text, so add it by hand", out.getvalue())

    def test_type_specific_gitignore_lines_go_before_the_block(self):
        for repo_type, line in (("rust", "/target/"), ("swift", "*.xcodeproj/"), ("android", "local.properties")):
            with self.subTest(repo_type=repo_type):
                gitignore = bootstrap.generate_files(
                    {"name": "sample", "repo_type": repo_type, "postgres": False, "scheme": "App",
                     "screenshots": False, "xcodegen": True}
                )[".gitignore"]
                before, block, after = bootstrap._split_managed_block(gitignore)
                self.assertEqual(after, "")
                self.assertIn(line, before.splitlines())

    def test_check_prints_the_block_state(self):
        self._commit(**{".gitignore": "node_modules/\n"})
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            bootstrap.print_repository_report(
                self.repo, {"repo_type": "nextjs"}, bootstrap.compare_repository(self.repo, self.files)
            )
        self.assertIn("managed block: missing; --adopt adds it", out.getvalue())
        self.assertIn("missing entries outside the managed block: ", out.getvalue())


class SeedScriptTests(unittest.TestCase):
    """--check and --adopt on the repository-owned Next.js baseline scripts."""

    AUDIT = bootstrap.NEXTJS_ENFORCED_AUDIT_SCRIPT
    AUDIT_TEST = "scripts/audit-production.test.mjs"
    TABLE = "scripts/baseline-table.mjs"
    VERIFY = "scripts/verify-baselines.mjs"
    VERIFY_TEST = "scripts/verify-baselines.test.mjs"
    REVIEW = "scripts/review-baselines.mjs"
    REVIEW_TEST = "scripts/review-baselines.test.mjs"

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.repo = Path(self._tmp.name) / "sample"
        self.repo.mkdir()
        self.files = _render("nextjs")
        # A fixture table: each seed's earlier release copy is the current
        # template plus a trailing comment, so no test depends on real tags.
        self.older = {rel: self.files[rel] + "// an earlier release\n" for rel in bootstrap.SEED_FILES}
        table = {rel: {bootstrap._digest(text): "v0.9.0"} for rel, text in self.older.items()}
        patcher = unittest.mock.patch.object(bootstrap, "SEED_DIGESTS", table)
        patcher.start()
        self.addCleanup(patcher.stop)

    def tearDown(self):
        self._tmp.cleanup()

    def _repo_with(self, **texts):
        """Write the render with some seeds replaced, then commit it all."""
        files = dict(self.files)
        files.update({getattr(self, name): text for name, text in texts.items()})
        for rel, text in files.items():
            path = self.repo / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
        for rel, target in bootstrap._links_for_files(self.files).items():
            (self.repo / rel).parent.mkdir(parents=True, exist_ok=True)
            (self.repo / rel).symlink_to(target)
        _git(self.repo, "init", "-q")
        _git(self.repo, "add", "-A")
        _git(self.repo, "commit", "-q", "-m", "init")

    def _seed_rows(self, actions):
        return {rel: (action, detail) for action, rel, detail in actions if rel in bootstrap.SEED_FILES}

    def test_unchanged_copies_of_an_earlier_release_are_brought_up_to_date(self):
        self._repo_with(REVIEW=self.older[self.REVIEW], REVIEW_TEST=self.older[self.REVIEW_TEST])
        report = bootstrap.compare_repository(self.repo, self.files)
        for rel in (self.REVIEW, self.REVIEW_TEST):
            self.assertEqual(report[rel], (
                "stale", "unchanged since gh-repo-bootstrapper v0.9.0 shipped it; --adopt brings it up to date",
            ))
        rows = self._seed_rows(bootstrap.adopt_repository(self.repo, self.files))
        detail = "unchanged since gh-repo-bootstrapper v0.9.0 shipped it; brought up to date"
        self.assertEqual(rows, {self.REVIEW: ("updated", detail), self.REVIEW_TEST: ("updated", detail)})
        for rel in bootstrap.SEED_FILES:
            self.assertEqual((self.repo / rel).read_text(encoding="utf-8"), self.files[rel])
        report = bootstrap.compare_repository(self.repo, self.files)
        self.assertTrue(all(report[rel] == ("same", None) for rel in bootstrap.SEED_FILES), report)

    def test_an_edited_seed_is_kept(self):
        edited = self.files[self.VERIFY] + "// ours\n"
        self._repo_with(VERIFY=edited)
        self.assertEqual(bootstrap.compare_repository(self.repo, self.files)[self.VERIFY],
                         ("differs", bootstrap.SEED_EDITED))
        rows = self._seed_rows(bootstrap.adopt_repository(self.repo, self.files))
        self.assertEqual(rows, {self.VERIFY: (
            "kept", "matches no released copy; not overwritten, so merge template changes by hand",
        )})
        self.assertEqual((self.repo / self.VERIFY).read_text(encoding="utf-8"), edited)

    def test_a_shipped_copy_with_crlf_line_endings_counts_as_edited(self):
        crlf = self.older[self.REVIEW].replace("\n", "\r\n")
        self._repo_with(REVIEW=crlf)
        self.assertEqual(bootstrap.compare_repository(self.repo, self.files)[self.REVIEW],
                         ("differs", bootstrap.SEED_EDITED))
        bootstrap.adopt_repository(self.repo, self.files)
        self.assertEqual((self.repo / self.REVIEW).read_bytes(), crlf.encode("utf-8"))

    def test_an_unchanged_seed_waits_for_an_edited_partner(self):
        edited = self.files[self.REVIEW_TEST] + "// ours\n"
        self._repo_with(REVIEW=self.older[self.REVIEW], REVIEW_TEST=edited)
        reason = ("it changes only together with scripts/review-baselines.test.mjs, which --adopt leaves "
                  "as it is; update them together by hand")
        self.assertEqual(bootstrap.compare_repository(self.repo, self.files)[self.REVIEW], (
            "stale", f"unchanged since gh-repo-bootstrapper v0.9.0 shipped it; --adopt keeps it, since {reason}",
        ))
        rows = self._seed_rows(bootstrap.adopt_repository(self.repo, self.files))
        self.assertEqual(rows[self.REVIEW], ("kept", f"unchanged since an earlier release, but {reason}"))
        self.assertEqual((self.repo / self.REVIEW).read_text(encoding="utf-8"), self.older[self.REVIEW])

    def test_a_held_shared_module_holds_back_every_group_that_imports_it(self):
        self._repo_with(
            AUDIT=self.files[self.AUDIT] + "// ours\n", TABLE=self.older[self.TABLE],
            VERIFY=self.older[self.VERIFY], VERIFY_TEST=self.older[self.VERIFY_TEST],
            REVIEW=self.older[self.REVIEW], REVIEW_TEST=self.older[self.REVIEW_TEST],
        )
        held = [self.TABLE, self.VERIFY, self.VERIFY_TEST, self.REVIEW, self.REVIEW_TEST]
        holds = bootstrap._seed_holds(bootstrap.compare_repository(self.repo, self.files))
        self.assertEqual(holds, {rel: [self.AUDIT] for rel in held})
        before = {rel: (self.repo / rel).read_bytes() for rel in bootstrap.SEED_FILES}
        rows = self._seed_rows(bootstrap.adopt_repository(self.repo, self.files))
        self.assertEqual({rel: action for rel, (action, _) in rows.items()},
                         {self.AUDIT: "kept", **{rel: "kept" for rel in held}})
        self.assertEqual({rel: (self.repo / rel).read_bytes() for rel in bootstrap.SEED_FILES}, before)

    def test_groups_that_share_only_an_up_to_date_module_change_independently(self):
        self._repo_with(AUDIT=self.files[self.AUDIT] + "// ours\n", AUDIT_TEST=self.older[self.AUDIT_TEST],
                        VERIFY=self.older[self.VERIFY], VERIFY_TEST=self.older[self.VERIFY_TEST])
        rows = self._seed_rows(bootstrap.adopt_repository(self.repo, self.files))
        self.assertEqual({rel: action for rel, (action, _) in rows.items()},
                         {self.AUDIT: "kept", self.AUDIT_TEST: "kept",
                          self.VERIFY: "updated", self.VERIFY_TEST: "updated"})
        self.assertEqual((self.repo / self.AUDIT_TEST).read_text(encoding="utf-8"), self.older[self.AUDIT_TEST])

    def test_a_seed_with_uncommitted_changes_is_refused_and_holds_its_group(self):
        self._repo_with(REVIEW=self.older[self.REVIEW])
        # The working copy is a shipped release's exact bytes, but uncommitted.
        (self.repo / self.REVIEW_TEST).write_text(self.older[self.REVIEW_TEST], encoding="utf-8")
        rows = self._seed_rows(bootstrap.adopt_repository(self.repo, self.files))
        self.assertEqual(rows[self.REVIEW_TEST],
                         ("refused", "needs the file tracked by git with no uncommitted changes"))
        self.assertEqual(rows[self.REVIEW][0], "kept")
        self.assertIn(self.REVIEW_TEST, rows[self.REVIEW][1])
        self.assertEqual((self.repo / self.REVIEW).read_text(encoding="utf-8"), self.older[self.REVIEW])

    def test_a_missing_partner_that_cannot_be_written_holds_its_group(self):
        self._repo_with(REVIEW=self.older[self.REVIEW])
        (self.repo / self.REVIEW_TEST).unlink()
        (self.repo / self.REVIEW_TEST).mkdir()
        self.assertEqual(bootstrap.compare_repository(self.repo, self.files)[self.REVIEW_TEST], ("missing", None))
        rows = self._seed_rows(bootstrap.adopt_repository(self.repo, self.files))
        self.assertEqual(rows[self.REVIEW_TEST][0], "refused")
        self.assertIn("something other than a file", rows[self.REVIEW_TEST][1])
        self.assertEqual(rows[self.REVIEW][0], "kept")
        self.assertIn(self.REVIEW_TEST, rows[self.REVIEW][1])
        self.assertEqual((self.repo / self.REVIEW).read_text(encoding="utf-8"), self.older[self.REVIEW])

    def test_an_up_to_date_partner_with_a_staged_change_holds_its_group(self):
        self._repo_with(REVIEW=self.older[self.REVIEW])
        # The working copy matches the template, but git has an edit staged.
        partner = self.repo / self.REVIEW_TEST
        partner.write_text(self.files[self.REVIEW_TEST] + "// staged\n", encoding="utf-8")
        _git(self.repo, "add", self.REVIEW_TEST)
        partner.write_text(self.files[self.REVIEW_TEST], encoding="utf-8")
        self.assertEqual(bootstrap.compare_repository(self.repo, self.files)[self.REVIEW_TEST], ("same", None))
        rows = self._seed_rows(bootstrap.adopt_repository(self.repo, self.files))
        self.assertEqual(rows[self.REVIEW_TEST][0], "kept")
        self.assertIn("uncommitted changes", rows[self.REVIEW_TEST][1])
        self.assertEqual(rows[self.REVIEW][0], "kept")
        self.assertIn(self.REVIEW_TEST, rows[self.REVIEW][1])
        self.assertEqual((self.repo / self.REVIEW).read_text(encoding="utf-8"), self.older[self.REVIEW])

    def test_a_missing_partner_with_a_staged_deletion_holds_its_group(self):
        self._repo_with(REVIEW=self.older[self.REVIEW])
        _git(self.repo, "rm", "-q", self.REVIEW_TEST)
        self.assertEqual(bootstrap.compare_repository(self.repo, self.files)[self.REVIEW_TEST], ("missing", None))
        rows = self._seed_rows(bootstrap.adopt_repository(self.repo, self.files))
        self.assertEqual(rows[self.REVIEW_TEST][0], "kept")
        self.assertIn("uncommitted change", rows[self.REVIEW_TEST][1])
        self.assertEqual(rows[self.REVIEW][0], "kept")
        self.assertIn(self.REVIEW_TEST, rows[self.REVIEW][1])
        self.assertFalse((self.repo / self.REVIEW_TEST).exists())
        self.assertEqual((self.repo / self.REVIEW).read_text(encoding="utf-8"), self.older[self.REVIEW])

    def test_an_ignored_missing_partner_is_refused_and_holds_its_group(self):
        self._repo_with(REVIEW=self.older[self.REVIEW])
        (self.repo / self.REVIEW_TEST).unlink()
        with (self.repo / ".gitignore").open("a", encoding="utf-8") as ignore:
            ignore.write(self.REVIEW_TEST + "\n")
        _git(self.repo, "commit", "-q", "-am", "ignore the review test")
        rows = self._seed_rows(bootstrap.adopt_repository(self.repo, self.files))
        self.assertEqual(rows[self.REVIEW_TEST], ("refused", "ignored by git; update the ignore rules before adopting"))
        self.assertEqual(rows[self.REVIEW][0], "kept")
        self.assertIn(self.REVIEW_TEST, rows[self.REVIEW][1])
        self.assertFalse((self.repo / self.REVIEW_TEST).exists())
        self.assertEqual((self.repo / self.REVIEW).read_text(encoding="utf-8"), self.older[self.REVIEW])

    def test_a_missing_seed_is_not_created_beside_a_held_group(self):
        self._repo_with(VERIFY=self.files[self.VERIFY] + "// ours\n", TABLE=self.older[self.TABLE],
                        AUDIT=self.older[self.AUDIT])
        (self.repo / self.AUDIT_TEST).unlink()
        _git(self.repo, "commit", "-q", "-am", "no audit test")
        reason = ("it changes only together with scripts/verify-baselines.mjs, which --adopt leaves as it is; "
                  "update them together by hand")
        self.assertEqual(bootstrap.compare_repository(self.repo, self.files)[self.AUDIT_TEST],
                         ("missing", f"--adopt does not create it, since {reason}"))
        rows = self._seed_rows(bootstrap.adopt_repository(self.repo, self.files))
        self.assertEqual(rows[self.AUDIT_TEST], ("kept", f"not created, but {reason}"))
        self.assertEqual(rows[self.AUDIT][0], "kept")
        self.assertFalse((self.repo / self.AUDIT_TEST).exists())
        self.assertEqual((self.repo / self.AUDIT).read_text(encoding="utf-8"), self.older[self.AUDIT])

    def test_a_seed_edited_after_the_scan_is_not_overwritten(self):
        self._repo_with(REVIEW=self.older[self.REVIEW])
        (self.repo / self.REVIEW).write_text(self.older[self.REVIEW] + "// ours\n", encoding="utf-8")
        self.assertEqual(bootstrap._adopt_seed(self.repo, self.REVIEW, self.files[self.REVIEW]),
                         ("refused", self.REVIEW, "edited locally since the scan; not overwritten"))
        self.assertEqual((self.repo / self.REVIEW).read_text(encoding="utf-8"), self.older[self.REVIEW] + "// ours\n")

    def _tagged_templates(self, releases: dict, current: str) -> Path:
        """A git history of templates/x.mjs, one tag per release, then current uncommitted."""
        templates = Path(self._tmp.name) / "history" / "templates"
        templates.mkdir(parents=True)
        _git(templates.parent, "init", "-q")
        for tag, body in releases.items():
            (templates / "x.mjs").write_text(body, encoding="utf-8")
            _git(templates.parent, "add", "-A")
            _git(templates.parent, "commit", "-q", "--allow-empty", "-m", tag)
            _git(templates.parent, "tag", tag)
        (templates / "x.mjs").write_text(current, encoding="utf-8")
        return templates

    def test_seed_digest_table_maps_each_shipped_copy_to_its_newest_release(self):
        templates = self._tagged_templates({"v0.1.0": "a\n", "v0.2.0": "b\n", "v0.10.0": "b\n", "v0.11.0": "c\n"},
                                           "c\n")
        with unittest.mock.patch.object(bootstrap, "TEMPLATES_DIR", templates), \
                unittest.mock.patch.object(bootstrap, "SEED_FILES", frozenset({"scripts/x.mjs"})):
            table = bootstrap.compute_seed_digests()
        self.assertEqual(table, {"scripts/x.mjs": {
            bootstrap._digest("a\n"): "v0.1.0", bootstrap._digest("b\n"): "v0.10.0",
        }})

    def test_seed_table_leaves_out_releases_newer_than_the_checkout(self):
        templates = self._tagged_templates({"v0.1.0": "a\n", "v0.2.0": "b\n", "v0.3.0": "c\n"}, "b\n")
        # An older checkout (its manifest records v0.2.0) that has fetched a later tag.
        (templates.parent / ".release-please-manifest.json").write_text('{".": "0.2.0"}\n', encoding="utf-8")
        recorded = {"scripts/x.mjs": {bootstrap._digest("a\n"): "v0.1.0"}}
        with unittest.mock.patch.object(bootstrap, "TEMPLATES_DIR", templates), \
                unittest.mock.patch.object(bootstrap, "SEED_FILES", frozenset({"scripts/x.mjs"})):
            self.assertEqual(bootstrap.compute_seed_digests(), recorded)
            self.assertEqual(validate_templates.check_seed_digests(recorded=recorded), [])

    def test_validator_flags_a_seed_table_missing_the_last_release(self):
        templates = self._tagged_templates({"v0.1.0": "a\n", "v0.2.0": "b\n"}, "b\n")
        with unittest.mock.patch.object(bootstrap, "TEMPLATES_DIR", templates), \
                unittest.mock.patch.object(bootstrap, "SEED_FILES", frozenset({"scripts/x.mjs"})):
            recorded = {"scripts/x.mjs": {bootstrap._digest("a\n"): "v0.1.0"}}
            self.assertEqual(validate_templates.check_seed_digests(recorded=recorded), [])
            # Changing the template after v0.2.0 makes v0.2.0's copy a shipped one.
            (templates / "x.mjs").write_text("c\n", encoding="utf-8")
            errors = validate_templates.check_seed_digests(recorded=recorded)
        self.assertTrue(any("SEED_DIGESTS is stale" in error for error in errors), errors)

    def test_seed_table_check_is_skipped_with_a_notice_in_a_shallow_clone(self):
        templates = self._tagged_templates({"v0.1.0": "a\n", "v0.2.0": "b\n"}, "b\n")
        clone = Path(self._tmp.name) / "shallow"
        # A shallow clone of a release keeps only that release's tag.
        subprocess.run(["git", "clone", "-q", "--depth", "1", "--branch", "v0.2.0",
                        templates.parent.as_uri(), str(clone)], check=True, capture_output=True)
        output = io.StringIO()
        with unittest.mock.patch.object(bootstrap, "TEMPLATES_DIR", clone / "templates"), \
                unittest.mock.patch.object(bootstrap, "SEED_FILES", frozenset({"scripts/x.mjs"})), \
                contextlib.redirect_stdout(output):
            self.assertEqual(bootstrap._release_tags(), ["v0.2.0"])
            recorded = {"scripts/x.mjs": {bootstrap._digest("a\n"): "v0.1.0"}}
            self.assertEqual(validate_templates.check_seed_digests(recorded=recorded), [])
        self.assertIn("skipped the SEED_DIGESTS check", output.getvalue())

    def test_seed_table_check_runs_in_a_shallow_clone_that_has_every_tag(self):
        templates = self._tagged_templates({"v0.1.0": "a\n", "v0.2.0": "b\n"}, "c\n")
        with unittest.mock.patch.object(bootstrap, "TEMPLATES_DIR", templates), \
                unittest.mock.patch.object(bootstrap, "SEED_FILES", frozenset({"scripts/x.mjs"})), \
                unittest.mock.patch.object(bootstrap, "_shallow_checkout", return_value=True):
            recorded = {"scripts/x.mjs": {bootstrap._digest("a\n"): "v0.1.0"}}
            errors = validate_templates.check_seed_digests(recorded=recorded)
        self.assertTrue(any("SEED_DIGESTS is stale" in error for error in errors), errors)

    def test_seed_table_check_is_skipped_with_a_notice_without_tags(self):
        output = io.StringIO()
        with unittest.mock.patch.object(bootstrap, "_release_tags", return_value=None), \
                contextlib.redirect_stdout(output):
            self.assertEqual(validate_templates.check_seed_digests(), [])
        self.assertIn("skipped the SEED_DIGESTS check", output.getvalue())


class StampTests(unittest.TestCase):
    def test_stamp_roundtrips_exact_bodies_including_malformed_line_endings(self):
        bodies = [
            "# Body\n", "# Body", "# CRLF\r\n",
            "---\nname: skill\n---\n\n# Body\n",
            "---\nname: skill\n---\n", "---\n",
        ]
        for body in bodies:
            with self.subTest(body=body):
                stamped = bootstrap.stamp(body)
                self.assertTrue(bootstrap.stamp_is_valid(stamped))
                self.assertEqual(bootstrap.read_stamp(stamped)[1], body)
                self.assertEqual(bootstrap.stamp(stamped), stamped)
                if body.startswith("---\n") and "\n---\n" in body:
                    self.assertIn("\n---\n" + bootstrap.STAMP_PREFIX, stamped)
                else:
                    self.assertTrue(stamped.startswith(bootstrap.STAMP_PREFIX))

    def test_frontmatter_only_without_newline_gets_a_valid_separated_stamp(self):
        stamped = bootstrap.stamp("---\nname: skill\n---")
        self.assertIn("\n---\n" + bootstrap.STAMP_PREFIX, stamped)
        self.assertTrue(bootstrap.stamp_is_valid(stamped))

    def test_stamp_follows_bom_and_crlf_frontmatter(self):
        cases = {
            "BOM+LF": ("\ufeff---\nname: skill\n---\n", "\n# Body\n"),
            "CRLF": ("---\r\nname: skill\r\n---\r\n", "\r\n# Body\r\n"),
            "BOM+CRLF": ("\ufeff---\r\nname: skill\r\n---\r\n", "\r\n# Body\r\n"),
        }
        for label, (frontmatter, rest) in cases.items():
            with self.subTest(label):
                body = frontmatter + rest
                eol = frontmatter[-2:] if frontmatter.endswith("\r\n") else "\n"
                stamped = bootstrap.stamp(body)
                marker = stamped[len(frontmatter):].split(eol, 1)[0]
                self.assertTrue(stamped.startswith(frontmatter + bootstrap.STAMP_PREFIX))
                self.assertEqual(stamped, frontmatter + marker + eol + rest)
                self.assertTrue(bootstrap.stamp_is_valid(stamped))
                self.assertEqual(bootstrap.read_stamp(stamped)[1], body)
                self.assertEqual(bootstrap.stamp(stamped), stamped)

    def test_crlf_frontmatter_only_without_newline_gets_a_crlf_separated_stamp(self):
        stamped = bootstrap.stamp("\ufeff---\r\nname: skill\r\n---")
        self.assertTrue(stamped.startswith("\ufeff---\r\nname: skill\r\n---\r\n" + bootstrap.STAMP_PREFIX))
        self.assertTrue(stamped.endswith(" -->\r\n"))
        self.assertTrue(bootstrap.stamp_is_valid(stamped))

    def test_invalid_duplicate_and_modified_stamps_do_not_validate(self):
        valid = bootstrap.stamp("# Body\n")
        marker = valid.splitlines(keepends=True)[0]
        for text in ("# No stamp\n", valid + "Local\n", marker + valid,
                     valid.replace("sha256=", "sha256=invalid")):
            with self.subTest(text=text):
                self.assertFalse(bootstrap.stamp_is_valid(text))


class RepositoryNameTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name).resolve()
        self.repo = self.root / "sample"
        self.repo.mkdir()
        (self.repo / "README.md").write_text("sample\n")
        _git(self.repo, "init", "-q")
        _git(self.repo, "add", "-A")
        _git(self.repo, "commit", "-q", "-m", "init")

    def tearDown(self):
        self._tmp.cleanup()

    def test_main_checkout_uses_its_directory_name(self):
        self.assertEqual(bootstrap.existing_repository_name(self.repo), "sample")

    def test_linked_worktree_uses_the_main_checkout_name(self):
        worktree = self.root / ".worktrees" / "sample" / "align"
        _git(self.repo, "worktree", "add", "-q", "--detach", str(worktree))
        self.assertEqual(bootstrap.existing_repository_name(worktree), "sample")

    def test_inherited_git_dir_does_not_name_another_repository(self):
        other = self.root / "other"
        other.mkdir()
        _git(other, "init", "-q")
        overrides = {"GIT_DIR": str(other / ".git"), "GIT_WORK_TREE": str(other)}
        with unittest.mock.patch.dict(os.environ, overrides):
            self.assertEqual(bootstrap.existing_repository_name(self.repo), "sample")

    def test_command_scope_git_config_is_kept(self):
        config = {"GIT_CONFIG_COUNT": "1", "GIT_CONFIG_KEY_0": "safe.directory",
                  "GIT_CONFIG_VALUE_0": "*"}
        seen = {}
        real_run = subprocess.run

        def spy(*args, **kwargs):
            seen.update(kwargs.get("env") or {})
            return real_run(*args, **kwargs)

        with unittest.mock.patch.dict(os.environ, config), \
                unittest.mock.patch.object(bootstrap.subprocess, "run", spy):
            self.assertEqual(bootstrap.existing_repository_name(self.repo), "sample")
        self.assertEqual(seen.get("GIT_CONFIG_KEY_0"), "safe.directory")

    def test_subdirectory_and_non_repository_keep_their_basename(self):
        nested = self.repo / "packages" / "web"
        nested.mkdir(parents=True)
        self.assertEqual(bootstrap.existing_repository_name(nested), "web")
        plain = self.root / "plain"
        plain.mkdir()
        self.assertEqual(bootstrap.existing_repository_name(plain), "plain")


class CommandLineTests(unittest.TestCase):
    def _run(self, *args):
        return subprocess.run(
            [sys.executable, str(Path(bootstrap.__file__)), *args], capture_output=True, text=True
        )

    def test_empty_path_is_rejected_before_any_other_flow(self):
        for flag in ("--check", "--adopt"):
            result = self._run(flag, "", "--type", "simple", "--non-interactive", "--name", "x")
            self.assertEqual(result.returncode, 1)
            self.assertIn("non-empty PATH", result.stderr)

    def test_adopt_summary_matches_what_was_written(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        cases = {
            "kept and refused only": (
                [("kept", "README.md", "differs"), ("refused", "AGENTS.md", "edited")], "Nothing was changed."),
            "something written": (
                [("wrote", "LICENSE", ""), ("refused", "AGENTS.md", "edited")], "Review the changes"),
        }
        for label, (actions, expected) in cases.items():
            with self.subTest(label):
                argv = ["bootstrap.py", "--adopt", tmp.name, "--type", "simple", "--non-interactive"]
                out = io.StringIO()
                with unittest.mock.patch.object(sys, "argv", argv), \
                        unittest.mock.patch.object(bootstrap, "adopt_repository", return_value=actions), \
                        contextlib.redirect_stdout(out), self.assertRaises(SystemExit):
                    bootstrap.main()
                self.assertIn(expected, out.getvalue())

    def test_adopt_exits_nonzero_when_it_refuses(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "AGENTS.md").write_text("## Ours\n")  # not in git: refused
            result = self._run("--adopt", tmp, "--type", "simple")
            self.assertEqual(result.returncode, 1, result.stdout)
            self.assertIn("refused  AGENTS.md", result.stdout)


# Row 1.6: findings A-12 (four refusals that did not name their cause) and A-15 (broken pipe).
class CheckReportWordingTests(unittest.TestCase):
    CRLF_ROW = "(CRLF or CR line endings; convert to LF first)"
    MIXED_ROW = "(CRLF and LF line endings mixed; convert to LF first)"
    STRAY_ROW = "(carriage return inside a line; remove it first)"
    BOM_ROW = "(byte-order mark before the first heading; remove it first)"
    SHADOWED = (
        "an unstamped file at a template skill's path; move it aside so --adopt can write the "
        "template skill, or rename the skill if it is the repository's own"
    )
    NOT_A_FILE = "something other than a file is at this path; move it aside"
    DASH = " \u2014 "  # what --adopt prints between a path and its detail

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.repo = Path(self._tmp.name) / "sample"
        self.repo.mkdir()
        self.files = _render("simple")
        bootstrap.adopt_repository(self.repo, self.files)
        self._commit("init")

    def _commit(self, message):
        _git(self.repo, "init", "-q")
        _git(self.repo, "add", "-A")
        _git(self.repo, "commit", "-q", "--allow-empty", "-m", message)

    def _tree(self):
        """Everything under the repository but .git, plus what git says changed."""
        tree = {}
        for directory, dirs, names in os.walk(self.repo):
            dirs[:] = [name for name in dirs if name != ".git"]
            for name in names + dirs:
                path = Path(directory) / name
                rel = path.relative_to(self.repo).as_posix()
                if path.is_symlink():
                    tree[rel] = ("link", os.readlink(path))
                elif path.is_dir():
                    tree[rel] = ("dir",)
                else:
                    tree[rel] = ("file", path.read_bytes())
        status = subprocess.run(
            ["git", "-C", str(self.repo), "status", "--porcelain"], capture_output=True, text=True, check=True
        ).stdout
        return tree, status

    def _cli(self, *args):
        return subprocess.run(
            [sys.executable, str(Path(bootstrap.__file__)), *args], capture_output=True, encoding="utf-8"
        )

    def _check_and_adopt(self):
        """Run --check and --adopt on the repository; assert neither changed it. Returns both outputs."""
        before = self._tree()
        checked = self._cli("--check", str(self.repo), "--type", "simple")
        self.assertEqual(self._tree(), before)
        adopted = self._cli("--adopt", str(self.repo), "--type", "simple", "--non-interactive")
        self.assertEqual(self._tree(), before)
        self.assertEqual(checked.returncode, 1, checked.stdout + checked.stderr)
        self.assertEqual(adopted.returncode, 1, adopted.stdout + adopted.stderr)
        return checked.stdout, adopted.stdout

    def test_crlf_agents_is_one_row_and_adopt_still_refuses(self):
        crlf = self.files["AGENTS.md"].replace("\n", "\r\n")
        (self.repo / "AGENTS.md").write_bytes(crlf.encode())
        self._commit("crlf")
        self.assertEqual(
            bootstrap.compare_repository(self.repo, self.files)["AGENTS.md"], ("differs", [("differs", self.CRLF_ROW)])
        )
        checked, adopted = self._check_and_adopt()
        self.assertIn(f"differs  {self.CRLF_ROW}", checked)
        self.assertNotIn("## Development workflow", checked)
        self.assertIn("refused  AGENTS.md" + self.DASH + "not LF-terminated UTF-8 text; update it by hand", adopted)

    def test_carriage_returns_in_repository_owned_text_do_not_change_the_state(self):
        # Only a file that differs gets the row, so a CR under ## Project specifics stays `same`.
        crlf = self.files["AGENTS.md"] + "Ours.\r\n"
        (self.repo / "AGENTS.md").write_bytes(crlf.encode())
        self._commit("owned crlf")
        self.assertEqual(bootstrap.compare_repository(self.repo, self.files)["AGENTS.md"], ("same", None))

    def test_crlf_agents_keeps_the_rows_its_line_endings_do_not_explain(self):
        # Only the per-section `differs` rows are meaningless for CRLF text; what is missing, local or retired is not.
        generated, owned = bootstrap._split_project_specifics(self.files["AGENTS.md"])
        retired = sorted(bootstrap.RETIRED_SECTIONS.difference(*bootstrap._TYPE_RETIRED_SECTIONS.values()))[0]
        cases = {
            "no Project specifics": (
                generated, [("differs", self.CRLF_ROW), ("missing", bootstrap.PROJECT_SPECIFICS)]
            ),
            "local and retired sections": (
                generated + f"{retired}\n\nOld text.\n\n## Our local rules\n\nKeep me.\n\n" + owned,
                [("differs", self.CRLF_ROW), ("retired", retired), ("local", "## Our local rules")],
            ),
        }
        for label, (text, expected_rows) in cases.items():
            for ending, name in (("\r\n", "CRLF"), ("\r", "CR")):
                with self.subTest(f"{label}, {name}"):
                    (self.repo / "AGENTS.md").write_bytes(text.replace("\n", ending).encode())
                    self._commit(f"{label} {name}")
                    rows = bootstrap.compare_repository(self.repo, self.files)["AGENTS.md"][1]
                    self.assertEqual([row for row in rows if row[0] != "same"], expected_rows)
                    checked, adopted = self._check_and_adopt()
                    self.assertIn(f"differs  {self.CRLF_ROW}\n", checked)
                    for status, heading in expected_rows[1:]:
                        self.assertIn(f"{status:<8} {heading}", checked)
                    self.assertNotIn("## Development workflow", checked)
                    self.assertIn(
                        "refused  AGENTS.md" + self.DASH + "not LF-terminated UTF-8 text; update it by hand", adopted)

    def test_crlf_agents_with_a_byte_order_mark_and_missing_sections_names_all_three(self):
        generated, _ = bootstrap._split_project_specifics(self.files["AGENTS.md"])
        (self.repo / "AGENTS.md").write_bytes(("\ufeff" + generated).replace("\n", "\r\n").encode())
        self._commit("bom, crlf, no Project specifics")
        rows = bootstrap.compare_repository(self.repo, self.files)["AGENTS.md"][1]
        self.assertEqual(
            [row for row in rows if row[0] != "same"],
            [("local", self.BOM_ROW), ("differs", self.CRLF_ROW), ("missing", bootstrap.PROJECT_SPECIFICS)],
        )

    def test_a_file_with_a_bare_lf_line_keeps_the_section_rows_and_names_the_carriage_return(self):
        # Only a file whose every line ends in CRLF or CR gets the collapse. With a bare LF line the sections that
        # hold no carriage return still compare, and a stray carriage return is not one a CRLF-to-LF converter removes.
        text = self.files["AGENTS.md"]
        phrase = "check status and read"
        with_carriage_return = phrase.replace(" and", "\rand", 1)
        self.assertIn(phrase, text)
        stray = text.replace(phrase, with_carriage_return, 1)
        mixed = text.replace("\n", "\r\n", 5)  # a few CRLF lines among LF ones
        mostly_crlf = text.replace("\n", "\r\n")[:-2] + "\n"  # CRLF everywhere but the last line
        both = mixed.replace(phrase, with_carriage_return, 1)
        cases = {
            "a carriage return inside a line": (stray, [self.STRAY_ROW]),
            "a few CRLF lines among LF ones": (mixed, [self.MIXED_ROW]),
            "CRLF lines and one bare LF line": (mostly_crlf, [self.MIXED_ROW]),
            "both": (both, [self.MIXED_ROW, self.STRAY_ROW]),
        }
        for label, (content, named) in cases.items():
            with self.subTest(label):
                (self.repo / "AGENTS.md").write_bytes(content.encode())
                self._commit(label)
                rows = bootstrap.compare_repository(self.repo, self.files)["AGENTS.md"][1]
                self.assertEqual(rows[: len(named)], [("differs", row) for row in named])
                self.assertNotIn(("differs", self.CRLF_ROW), rows)
                self.assertIn(("differs", "## Development workflow"), rows)
                checked, adopted = self._check_and_adopt()
                for row in named:
                    self.assertIn(f"differs  {row}\n", checked)
                self.assertIn("differs  ## Development workflow\n", checked)
                self.assertNotIn("CRLF or CR", checked)
                self.assertIn(
                    "refused  AGENTS.md" + self.DASH + "not LF-terminated UTF-8 text; update it by hand", adopted)
        # Converting CRLF to LF clears the mixed endings and leaves the stray character, which is named until removed.
        (self.repo / "AGENTS.md").write_bytes(both.replace("\r\n", "\n").encode())
        self._commit("converted")
        rows = bootstrap.compare_repository(self.repo, self.files)["AGENTS.md"][1]
        self.assertEqual(rows[0], ("differs", self.STRAY_ROW))
        self.assertNotIn(("differs", self.MIXED_ROW), rows)
        (self.repo / "AGENTS.md").write_bytes(both.replace("\r\n", "\n").replace("\r", " ").encode())
        self._commit("removed")
        self.assertEqual(bootstrap.compare_repository(self.repo, self.files)["AGENTS.md"], ("same", None))

    def test_compare_agents_keeps_every_row_for_crlf_text_so_a_rebuild_still_refuses(self):
        # The one row belongs to the --check report; rebuild_agents relies on compare_agents' local and retired rows.
        generated, owned = bootstrap._split_project_specifics(self.files["AGENTS.md"])
        retired = sorted(bootstrap.RETIRED_SECTIONS.difference(*bootstrap._TYPE_RETIRED_SECTIONS.values()))[0]
        actual = generated + f"{retired}\n\nOld text.\n\n## Our local rules\n\nKeep me.\n\n" + owned
        for text in (actual, actual.replace("\n", "\r\n")):
            rows = bootstrap.compare_agents(self.files["AGENTS.md"], text)
            self.assertIn(("local", "## Our local rules"), rows)
            self.assertIn(("retired", retired), rows)
            with self.assertRaises(ValueError):
                bootstrap.rebuild_agents(self.files["AGENTS.md"], text)

    def test_byte_order_mark_is_one_row_and_adopt_still_refuses(self):
        marked = "\ufeff" + self.files["AGENTS.md"]
        (self.repo / "AGENTS.md").write_bytes(marked.encode())
        self._commit("bom")
        rows = bootstrap.compare_agents(self.files["AGENTS.md"], marked)
        self.assertEqual([row for row in rows if row[0] != "same"], [("local", self.BOM_ROW)])
        self.assertIn(("same", "# Working in this repo"), rows)  # the heading is read, not reported missing
        self.assertEqual(bootstrap.compare_repository(self.repo, self.files)["AGENTS.md"], ("differs", rows))
        checked, adopted = self._check_and_adopt()
        self.assertIn(f"local    {self.BOM_ROW}\n", checked)  # no "move under ## Project specifics" hint
        self.assertNotIn("text before the first heading", checked)
        self.assertNotIn("# Working in this repo", checked)
        self.assertIn(
            f"refused  AGENTS.md{self.DASH}remove the byte-order mark at the start of the file first\n", adopted)
        # Both causes are named when a file has both.
        (self.repo / "AGENTS.md").write_bytes(marked.replace("\n", "\r\n").encode())
        self.assertEqual(
            bootstrap.compare_repository(self.repo, self.files)["AGENTS.md"],
            ("differs", [("local", self.BOM_ROW), ("differs", self.CRLF_ROW)]),
        )

    def test_unstamped_file_at_a_template_skill_path_names_its_cause(self):
        rel = ".agents/skills/delegation/SKILL.md"
        for label, text in {"empty": "", "other text": "# Not the template\n"}.items():
            with self.subTest(label):
                (self.repo / rel).write_text(text)
                self._commit(label)
                self.assertEqual(bootstrap.compare_repository(self.repo, self.files)[rel], ("shadowed", self.SHADOWED))
                checked, adopted = self._check_and_adopt()
                self.assertIn(f"{'shadowed':<{bootstrap.REPORT_STATUS_WIDTH}} {rel}\n      {self.SHADOWED}\n", checked)
                self.assertIn(f"refused  {rel}{self.DASH}{self.SHADOWED}\n", adopted)
                self.assertEqual((self.repo / rel).read_text(), text)

    def test_directory_at_an_owned_file_path_is_refused_like_a_seed_script(self):
        rel = "docs/branch-protection-runbook.md"
        (self.repo / rel).unlink()
        (self.repo / rel).mkdir()
        (self.repo / rel / "notes.txt").write_text("Ours.\n")
        self._commit("directory")
        self.assertEqual(bootstrap.compare_repository(self.repo, self.files)[rel], ("missing", None))
        checked, adopted = self._check_and_adopt()
        self.assertIn(f"refused  {rel}{self.DASH}{self.NOT_A_FILE}\n", adopted)
        self.assertNotIn("FileExistsError", adopted)
        self.assertEqual((self.repo / rel / "notes.txt").read_text(), "Ours.\n")
        # The seed-script path says the same thing in the same words.
        nextjs, seed = _render("nextjs"), "scripts/audit-production.mjs"
        other = Path(self._tmp.name) / "web"
        (other / seed).mkdir(parents=True)
        self.assertIn(("refused", seed, self.NOT_A_FILE), bootstrap.adopt_repository(other, nextjs))
        self.assertEqual(list((other / seed).iterdir()), [])

    def test_file_where_a_folder_belongs_is_refused_in_the_same_words(self):
        shutil.rmtree(self.repo / "docs")
        (self.repo / "docs").write_text("Ours.\n")
        self._commit("docs is a file")
        before = self._tree()
        actions = {rel: (action, detail) for action, rel, detail in bootstrap.adopt_repository(self.repo, self.files)}
        for rel in ("docs/branch-protection-runbook.md", "docs/current-work.md"):
            self.assertEqual(actions[rel], ("refused", self.NOT_A_FILE))
        self.assertEqual(self._tree(), before)

    def _run_with_stdout_closed(self, *args, answers=None):
        """Run bootstrap.py with stdout a pipe whose reader has already left.

        With answers, stdout is unbuffered, as under many CI runners and
        agent harnesses, so the first prompt reaches the closed pipe at once
        (buffered, input() drops the failed flush and the dry run's own
        handler catches the later one).
        """
        reader, writer = os.pipe()
        os.close(reader)
        env = os.environ if answers is None else {**os.environ, "PYTHONUNBUFFERED": "1"}
        try:
            return subprocess.run(
                [sys.executable, str(Path(bootstrap.__file__)), *args],
                input=answers, stdout=writer, stderr=subprocess.PIPE, encoding="utf-8", env=env,
            )
        finally:
            os.close(writer)

    def _assert_quiet(self, result):
        for noise in ("Traceback", "BrokenPipeError", "Exception ignored"):
            self.assertNotIn(noise, result.stderr)
        self.assertEqual(result.stderr, "")

    def test_dry_run_into_a_closed_pipe_exits_quietly(self):
        result = self._run_with_stdout_closed("--name", "x", "--type", "simple", "--dry-run", "--non-interactive")
        self._assert_quiet(result)
        self.assertEqual(result.returncode, 0)

    def test_dry_run_asking_its_questions_into_a_closed_pipe_exits_quietly(self):
        # `--dry-run | head -0` without --org: the owner prompt is the first write.
        result = self._run_with_stdout_closed("--name", "x", "--type", "simple", "--dry-run",
                                              answers="example-org\n" + "\n" * 20)
        self._assert_quiet(result)
        self.assertEqual(result.returncode, 0)

    def test_configure_only_dry_run_into_a_closed_pipe_still_fails(self):
        # The combination is refused after the questions; a closed pipe must not turn that into success.
        result = self._run_with_stdout_closed("--name", "x", "--type", "simple", "--configure-only",
                                              "--dry-run", answers="example-org\n" + "\n" * 20)
        self.assertNotEqual(result.returncode, 0)

    def test_non_interactive_dry_run_into_a_closed_pipe_keeps_its_refusals(self):
        # The --postgres warning is written before the missing --scheme is refused.
        args = ("--name", "x", "--type", "swift", "--postgres", "--dry-run", "--non-interactive")
        reader, writer = os.pipe()
        os.close(reader)
        try:
            result = subprocess.run(
                [sys.executable, str(Path(bootstrap.__file__)), *args],
                stdout=writer, stderr=subprocess.PIPE, encoding="utf-8",
                env={**os.environ, "PYTHONUNBUFFERED": "1"},
            )
        finally:
            os.close(writer)
        self.assertEqual(result.returncode, 1)
        self.assertIn("--scheme", result.stderr)
        self.assertNotIn("Traceback", result.stderr)

    def test_creating_run_whose_reader_leaves_during_the_questions_still_fails(self):
        # Only a dry run may end quietly; a creating run must not hide that it stopped.
        with unittest.mock.patch.object(sys, "argv", ["bootstrap.py", "--name", "x", "--type", "simple"]), \
                unittest.mock.patch.object(bootstrap, "check_dependencies"), \
                unittest.mock.patch.object(bootstrap, "gather_config", side_effect=BrokenPipeError), \
                unittest.mock.patch.object(bootstrap, "_stdout_reader_left") as left:
            with self.assertRaises(BrokenPipeError):
                bootstrap.main()
        left.assert_not_called()

    def test_dry_run_read_by_a_reader_that_leaves_early_exits_quietly(self):
        # `--dry-run | head -1`: the nextjs output (over 200 KB) is larger than a pipe holds.
        proc = subprocess.Popen(
            [sys.executable, str(Path(bootstrap.__file__)), "--name", "x", "--type", "nextjs", "--dry-run",
             "--non-interactive"],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, encoding="utf-8",
        )
        proc.stdout.readline()
        proc.stdout.close()
        stderr = proc.stderr.read()
        proc.stderr.close()
        self.assertEqual(proc.wait(timeout=60), 0)
        self.assertEqual(stderr, "")

    def test_check_into_a_closed_pipe_exits_quietly_with_its_usual_status(self):
        aligned = self._run_with_stdout_closed("--check", str(self.repo), "--type", "simple")
        self._assert_quiet(aligned)
        self.assertEqual(aligned.returncode, 0)
        (self.repo / "docs/current-work.md").unlink()
        drifted = self._run_with_stdout_closed("--check", str(self.repo), "--type", "simple")
        self._assert_quiet(drifted)
        self.assertEqual(drifted.returncode, 1)


    def test_output_with_stdout_closed_from_the_start_keeps_its_status(self):
        # `>&-`: sys.stdout is None, so there is nothing to flush and nothing to break.
        def run(*args):
            return subprocess.run(
                ["sh", "-c", 'exec "$@" >&-', "sh", sys.executable, str(Path(bootstrap.__file__)), *args],
                stderr=subprocess.PIPE, encoding="utf-8",
            )

        dry_run = run("--name", "x", "--type", "simple", "--dry-run", "--non-interactive")
        self.assertEqual((dry_run.returncode, dry_run.stderr), (0, ""))
        aligned = run("--check", str(self.repo), "--type", "simple")
        self.assertEqual((aligned.returncode, aligned.stderr), (0, ""))
        (self.repo / "docs/current-work.md").unlink()
        drifted = run("--check", str(self.repo), "--type", "simple")
        self.assertEqual((drifted.returncode, drifted.stderr), (1, ""))


# A-06: the diff --check prints for an unstamped, locally modified workflow.
class LegacyWorkflowDiffBaseTests(unittest.TestCase):
    PR_TITLE = ".github/workflows/pr-title-check.yml"
    RELEASE = ".github/workflows/release-please.yml"

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.repo = Path(self._tmp.name) / "sample"
        self.repo.mkdir()
        self.files = _render("nextjs")

    def _released(self, tag, name):
        result = subprocess.run(
            ["git", "-C", str(Path(bootstrap.__file__).parent), "show", f"{tag}:templates/{name}"],
            capture_output=True, text=True, encoding="utf-8",
        )
        if result.returncode or not bootstrap._workflow_diff_tags():
            # No tag to read, or a shallow checkout: --check skips the workflow diff there.
            _skip_without_tags(self, result.stderr or "the tags stop short of the unstamped releases, or the checkout is shallow")
        return result.stdout

    @staticmethod
    def _fork(body):
        """`body` with its first step renamed, and that step's original line."""
        step = re.search(r"(?m)^ +- name: .+$", body)
        return body[:step.end()] + " (ours)" + body[step.end():], step[0]

    def _commit(self, bodies):
        for rel, body in bodies.items():
            path = self.repo / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(body, encoding="utf-8")
        _git(self.repo, "init", "-q")
        _git(self.repo, "add", "-A")
        _git(self.repo, "commit", "-q", "--allow-empty", "-m", "fork")

    def _assert_only_the_fork_edit(self, rel, body, step, base):
        """--check's diff of `body` lists just the renamed `step`, from the base `base` names."""
        self._commit({rel: body})
        status, detail = bootstrap.compare_repository(self.repo, self.files)[rel]
        self.assertEqual(status, "local-modified")
        lines = detail.splitlines()
        self.assertEqual([line for line in lines[2:] if line[0] in "+-"], ["-" + step, "+" + step + " (ours)"])
        self.assertEqual(lines[0], f"--- {base}")

    def test_diff_names_the_release_a_later_workflow_was_forked_from(self):
        for rel, name, tag in (
            (self.RELEASE, "release-please-nextjs.yml", "v0.11.0"),
            (self.RELEASE, "release-please-nextjs.yml", "v0.12.0"),
            (self.PR_TITLE, "pr-title-check.yml", "v0.14.0"),
        ):
            with self.subTest(tag=tag, rel=rel):
                body, step = self._fork(self._released(tag, name))
                self._assert_only_the_fork_edit(rel, body, step, f"legacy/{tag}/{rel}")

    def test_diff_names_the_current_template_when_the_workflow_was_forked_from_it(self):
        if not bootstrap._workflow_diff_tags():
            _skip_without_tags(self, "the tags stop short of the unstamped releases, or the checkout is shallow")
        for rel in (self.RELEASE, self.PR_TITLE):
            with self.subTest(rel=rel):
                body, step = self._fork(bootstrap.read_stamp(self.files[rel], True)[1])
                self._assert_only_the_fork_edit(rel, body, step, f"current/{rel}")

    def test_diff_of_a_fork_from_an_earlier_release_still_names_that_release(self):
        # v0.4.0 first shipped the body v0.5.0 carried; v0.8.1 is the last unstamped release.
        for tag, first in (("v0.5.0", "v0.4.0"), ("v0.8.1", "v0.8.1")):
            with self.subTest(tag=tag):
                body, step = self._fork(self._released(tag, "release-please-nextjs.yml"))
                self._assert_only_the_fork_edit(self.RELEASE, body, step, f"legacy/{first}/{self.RELEASE}")

    def test_widened_diff_leaves_the_state_and_the_adopt_refusal_alone(self):
        body, _ = self._fork(self._released("v0.12.0", "release-please-nextjs.yml"))
        self._commit({self.RELEASE: body})
        self.assertEqual(bootstrap.compare_repository(self.repo, self.files)[self.RELEASE][0], "local-modified")
        rows = {path: (action, why) for action, path, why in bootstrap.adopt_repository(self.repo, self.files)}
        self.assertEqual(rows[self.RELEASE][0], "refused")
        self.assertTrue(rows[self.RELEASE][1].startswith("edited locally; move the repository's own jobs"), rows)
        self.assertEqual((self.repo / self.RELEASE).read_text(encoding="utf-8"), body)

    def test_diff_of_an_unedited_unstamped_release_body_says_only_the_stamp_is_missing(self):
        body = self._released("v0.12.0", "release-please-nextjs.yml")
        self._commit({self.RELEASE: body})
        status, detail = bootstrap.compare_repository(self.repo, self.files)[self.RELEASE]
        self.assertEqual(status, "local-modified")
        self.assertEqual(detail, f"identical to legacy/v0.12.0/{self.RELEASE} apart from the missing ownership stamp")

    def test_diff_names_another_types_template_and_points_at_the_type(self):
        # A gated release workflow after v0.8.1, checked under --type simple: replacing it would drop the test gate.
        self.files = _render("simple")
        gated = self._released("v0.12.0", "release-please-gated.yml")
        label = "legacy/v0.12.0/templates/release-please-gated.yml"
        self._commit({self.RELEASE: gated})
        status, detail = bootstrap.compare_repository(self.repo, self.files)[self.RELEASE]
        self.assertEqual(status, "local-modified")
        self.assertEqual(
            detail,
            f"identical to {label} apart from the missing ownership stamp, "
            "but this --type renders release-please-simple.yml; check --type",
        )
        rows = {path: (action, why) for action, path, why in bootstrap.adopt_repository(self.repo, self.files)}
        self.assertEqual(rows[self.RELEASE], ("refused", detail))
        self.assertEqual((self.repo / self.RELEASE).read_text(encoding="utf-8"), gated)
        body, step = self._fork(gated)
        self._assert_only_the_fork_edit(self.RELEASE, body, step, label)

    def test_diff_is_skipped_with_one_notice_when_git_cannot_list_release_tags(self):
        runbook = "docs/branch-protection-runbook.md"
        bodies = {rel: bootstrap.read_stamp(self.files[rel], True)[1] + "# ours\n" for rel in (self.RELEASE, self.PR_TITLE)}
        bodies[runbook] = _LEGACY_FIXTURES["sources"]["v0.5.5"]["docs-branch-protection-runbook.md"] + "\nOurs.\n"
        self._commit(bodies)
        workflows_first = self.files
        docs_first = {runbook: self.files[runbook], **self.files}
        for tags in (None, []):
            for order, files in (("workflows first", workflows_first), ("docs first", docs_first)):
                with self.subTest(tags=tags, order=order), \
                        unittest.mock.patch.object(bootstrap, "_release_tags", return_value=tags):
                    errors = io.StringIO()
                    with contextlib.redirect_stderr(errors):
                        report = bootstrap.compare_repository(self.repo, files)
                    for rel in bodies:
                        self.assertEqual(report[rel], ("local-modified", None))
                    self.assertEqual(len(errors.getvalue().splitlines()), 1, errors.getvalue())
                    self.assertIn("skipped the diff against legacy template docs", errors.getvalue())

    def test_adopt_tells_an_unedited_unstamped_release_copy_to_be_deleted_and_regenerated(self):
        body = self._released("v0.12.0", "release-please-nextjs.yml")
        self._commit({self.RELEASE: body})
        base = f"legacy/v0.12.0/{self.RELEASE}"
        rows = {path: (action, why) for action, path, why in bootstrap.adopt_repository(self.repo, self.files)}
        self.assertEqual(rows[self.RELEASE], (
            "refused",
            f"an unstamped copy of {base}; delete the file and re-run --adopt to write the stamped version",
        ))
        self.assertEqual((self.repo / self.RELEASE).read_text(encoding="utf-8"), body)
        # The advice works: the file is missing, so --adopt writes the stamped template.
        (self.repo / self.RELEASE).unlink()
        rows = {path: action for action, path, _ in bootstrap.adopt_repository(self.repo, self.files)}
        self.assertEqual(rows[self.RELEASE], "wrote")
        self.assertEqual((self.repo / self.RELEASE).read_text(encoding="utf-8"), self.files[self.RELEASE])

    def test_a_run_reads_each_release_template_once_for_workflows_and_docs(self):
        runbook = "docs/branch-protection-runbook.md"
        fork, _ = self._fork(self._released("v0.12.0", "release-please-nextjs.yml"))
        self._commit({
            self.RELEASE: fork,
            runbook: _LEGACY_FIXTURES["sources"]["v0.5.5"]["docs-branch-protection-runbook.md"] + "\nOurs.\n",
        })
        docs_first = {runbook: self.files[runbook], **self.files}
        for order, files in (("workflows first", self.files), ("docs first", docs_first)):
            # Popen, which subprocess.run starts too: a release read runs git under a timeout of its own.
            with self.subTest(order), unittest.mock.patch("subprocess.Popen", wraps=subprocess.Popen) as popen:
                report = bootstrap.compare_repository(self.repo, files)
            shown = [tuple(call.args[0]) for call in popen.call_args_list if "show" in call.args[0]]
            # Both readers ran (each diff names its base) ...
            self.assertTrue(report[self.RELEASE][1].startswith(f"--- legacy/v0.12.0/{self.RELEASE}"), report[self.RELEASE])
            self.assertTrue(report[runbook][1].startswith(f"--- legacy/{runbook}"), report[runbook])
            self.assertTrue(any(args[-1].endswith(":templates/release-please-nextjs.yml") for args in shown))
            self.assertTrue(any(args[-1].endswith(":templates/docs-branch-protection-runbook.md") for args in shown))
            # ... and no template was read at a tag twice.
            repeated = sorted({args[-1] for args in shown if shown.count(args) > 1})
            self.assertEqual(repeated, [])

    def test_diff_is_skipped_with_one_notice_when_the_tags_do_not_reach_the_unstamped_releases(self):
        body, _ = self._fork(self._released("v0.12.0", "release-please-nextjs.yml"))
        self._commit({self.RELEASE: body})
        tags = bootstrap._release_tags()
        # A shallow clone has the tags it has: here every one, there only a later release.
        for label, listed, shallow in (
            ("shallow, every tag", tags, True),
            ("only releases after v0.8.1", ["v0.12.0", "v0.16.0"], False),
        ):
            with self.subTest(label), \
                    unittest.mock.patch.object(bootstrap, "_release_tags", return_value=listed), \
                    unittest.mock.patch.object(bootstrap, "_shallow_checkout", return_value=shallow):
                errors = io.StringIO()
                with contextlib.redirect_stderr(errors):
                    report = bootstrap.compare_repository(self.repo, self.files)
                self.assertEqual(report[self.RELEASE], ("local-modified", None))
                self.assertEqual(len(errors.getvalue().splitlines()), 1, errors.getvalue())
                self.assertIn("shallow or incomplete clone", errors.getvalue())

    def test_diff_still_works_in_a_deep_clone_missing_a_few_old_tags(self):
        body, step = self._fork(self._released("v0.12.0", "release-please-nextjs.yml"))
        tags = [tag for tag in bootstrap._release_tags() if tag not in ("v0.1.0", "v0.2.0", "v0.5.0")]
        with unittest.mock.patch.object(bootstrap, "_release_tags", return_value=tags), \
                unittest.mock.patch.object(bootstrap, "_shallow_checkout", return_value=False):
            errors = io.StringIO()
            with contextlib.redirect_stderr(errors):
                self._assert_only_the_fork_edit(self.RELEASE, body, step, f"legacy/v0.12.0/{self.RELEASE}")
        self.assertEqual(errors.getvalue(), "")

    def test_check_in_a_shallow_clone_at_a_later_release_prints_the_notice_and_no_diff(self):
        # The case for a shallow clone is real: a clone at one release has that release's tag and no earlier one,
        # so a workflow forked from v0.12.0 would otherwise be diffed against v0.16.0 and show its changes as ours.
        checkout = Path(bootstrap.__file__).resolve().parent
        clone = Path(self._tmp.name) / "shallow"
        cloned = subprocess.run(
            ["git", "-c", "advice.detachedHead=false", "clone", "-q", "--depth", "1", "--branch", "v0.16.0",
             checkout.as_uri(), str(clone)],
            capture_output=True, text=True, env=bootstrap._git_env(),
        )
        if cloned.returncode:
            _skip_without_tags(self, cloned.stderr)
        # Run this checkout's bootstrapper and templates in the clone's shallow history.
        shutil.copy2(checkout / "bootstrap.py", clone / "bootstrap.py")
        shutil.rmtree(clone / "templates")
        shutil.copytree(checkout / "templates", clone / "templates")
        body, _ = self._fork(self._released("v0.12.0", "release-please-nextjs.yml"))
        self._commit({self.RELEASE: body})
        result = subprocess.run(
            [sys.executable, str(clone / "bootstrap.py"), "--check", str(self.repo), "--type", "nextjs",
             "--non-interactive"],
            capture_output=True, text=True,
        )
        self.assertIn(f"local-modified {self.RELEASE}\n", result.stdout)
        self.assertNotRegex(result.stdout, r"--- (current|legacy)/")
        self.assertEqual(len(result.stderr.splitlines()), 1, result.stderr)
        self.assertIn("shallow or incomplete clone", result.stderr)


# A-02: a quoted item in a flow sequence, and the line a refusal names.
class QuotedFlowSequenceTests(unittest.TestCase):
    RELEASE = ".github/workflows/release-please.yml"
    TEST = ".github/workflows/test.yml"
    HEAD = "name: t\non:\n  workflow_call:\n    inputs:\n      full:\n        type: boolean\n"

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.repo = Path(self._tmp.name) / "sample"
        self.repo.mkdir()

    def _write(self, rel, text):
        path = self.repo / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)

    def _commit_all(self):
        _git(self.repo, "init", "-q")
        _git(self.repo, "add", "-A")
        _git(self.repo, "commit", "-q", "-m", "init")

    def _adopt(self, files):
        return {path: (action, detail) for action, path, detail in bootstrap.adopt_repository(self.repo, files)}

    def _release_body(self):
        return bootstrap.read_stamp(_render("python")[self.RELEASE], True)[1]

    def _declared_with(self, line):
        """What the reader finds declared by a test.yml that holds `line` in a matrix."""
        text = self.HEAD + "jobs:\n  test:\n    strategy:\n      matrix:\n        " + line + "\n"
        return bootstrap._declared_inputs(text)

    def test_adopt_writes_the_release_workflow_beside_a_test_yml_with_quoted_flow_items(self):
        files = _render("python")
        plain = "python-version-file: .python-version"
        self.assertIn(plain, files[self.TEST])
        lines = {
            "double-quoted matrix": 'python-version: ["3.11", "3.12"]',
            "mixed quotes": "python-version: [\"3.10\", '3.11']",
            "node version": 'node-version: ["20.x"]',
            "branches": 'branches: ["main"]',
            "paths": "paths: ['**.py']",
        }
        for label, line in lines.items():
            for state in ("missing", "stale"):
                with self.subTest(label, state=state):
                    self.repo = Path(self._tmp.name) / f"{label}-{state}".replace(" ", "-")
                    self.repo.mkdir()
                    for rel, text in files.items():
                        self._write(rel, text)
                    self._write(self.TEST, files[self.TEST].replace(plain, line))
                    if state == "missing":
                        (self.repo / self.RELEASE).unlink()
                    else:
                        self._write(self.RELEASE, bootstrap.read_stamp(files[self.RELEASE], True)[1])
                    self._commit_all()
                    action, detail = self._adopt(files)[self.RELEASE]
                    self.assertEqual(action, "wrote" if state == "missing" else "updated", detail)
                    self.assertTrue(bootstrap.stamp_is_valid((self.repo / self.RELEASE).read_text(), True))

    def test_a_test_yml_with_quoted_items_is_read_and_declares_its_inputs(self):
        for line in (
            "python-version: [\"3.10\", '3.11']",
            'node-version: ["20.x"]',
            "paths: ['**.py']",
            "tags: [ 'v1' , \"v2\",  v3 ]",
            'names: ["a, b", "c]d", "e[f", "g#h", "- i", "j: k", "---", "&l", "*m", "!n", "|", ""]',
            "names: [\"{}\", '{a: b}', \"'\", '\"']",
        ):
            with self.subTest(line):
                self.assertEqual(self._declared_with(line), ["full"])

    def test_quoted_events_are_read_as_whole_strings(self):
        import yaml

        def truth(text):
            data = yaml.safe_load(text)
            on = data.get("on", data.get(True))
            return [] if "workflow_call" in on else None

        for events in (
            '["push", "workflow_call"]', "['workflow_call']", '[push, "workflow_call"]', "[ 'push' , workflow_call ]",
            '["workflow_call,push"]', '["a, workflow_call"]', '["push, workflow_call", pull_request]',
            '["workflow_call "]', '[" workflow_call"]', '["x]", workflow_call]', '["workflow_call#"]',
            '["push"]', "[]", "['']",
        ):
            with self.subTest(events):
                text = f"on: {events}\n"
                self.assertEqual(bootstrap._declared_inputs(text), truth(text))

    def test_quoted_flow_items_are_accepted_or_refused_whole(self):
        import yaml

        accepted = [
            '["a"]', "['a']", "[\"a\", 'b', c]", '[ "a" ,"b" ]', '[""]', "['']", '["a,b"]', "['a,b']", '["a]"]',
            '["[a"]', '["a#b"]', '["a #b"]', '["a: b"]', '["a:b"]', '["{a"]', '["- a"]', '["? a"]', '["- "]',
            '["a" ] # c: d', '["a"]  ', "[\"a'b\"]", "['a\"b']", '["a b"]', '["*"]', '["a\u00e9"]',
        ]
        for text in accepted:
            with self.subTest(text):
                value = bootstrap._value(text)
                self.assertTrue(value, text)
                self.assertEqual(bootstrap._flow_items(value), yaml.safe_load(text))
        refused = [
            '["a\\"b"]', '["a\\nb"]', '["\\u0041"]', '["a\\\\"]', "['it''s']", "['a''']", "[''']",
            '["a" "b"]', "['a' 'b']", '["a"b"]', '["a"b]', '["a",]', '["a", ]', '[,"a"]', '["a",, "b"]',
            '["a":b]', '["a": b]', '["a" : b]', '[a: "b"]', '[? "a"]', '[&x "a"]', '[*x]', '[!!str "a"]',
            '[["a"]]', '["a", [b]]', '[{}]', '[{"a": 1}]', '{"a": 1}', '{ "a" }', '["a"] x', '["a"]]', '[["a"]',
            '["a', '["a"', '["a",', '[', '["a" # c', '["a\tb"]', '["a\x00b"]', '["a\x7fb"]', '["a\x1bb"]',
        ]
        for text in refused:
            with self.subTest(text):
                self.assertIsNone(bootstrap._value(text), text)

    def test_every_short_flow_sequence_the_reader_admits_parses_the_same_in_pyyaml(self):
        import yaml

        admitted = 0
        for length in range(7):
            for combo in itertools.product("\"', a#\\][:", repeat=length):
                text = "[" + "".join(combo)
                value = bootstrap._value(text)
                if not value or value[0] != "[":
                    continue
                admitted += 1
                try:
                    expected = yaml.safe_load(text)
                except yaml.YAMLError:
                    self.fail(f"{text!r} is admitted but is not YAML")
                self.assertEqual(bootstrap._flow_items(value), expected, text)
        self.assertGreater(admitted, 1000)

    def test_a_refusal_names_the_line_and_shows_it(self):
        sentence = "cannot verify the inputs .github/workflows/test.yml declares; check them by hand"
        cases = {
            "quoted item spanning lines": (self.HEAD + 'x: ["3.11\n  ", "3.12"]\n', 7, 'x: ["3.11'),
            "sequence spanning lines": (self.HEAD + 'jobs:\n  t:\n    x: [\n      "3.11"]\n', 9, "x: ["),
            "escape in a quoted item": (self.HEAD + 'x: ["a\\n"]\n', 7, 'x: ["a\\n"]'),
            "quote inside a quoted item": (self.HEAD + "x: ['it''s']\n", 7, "x: ['it''s']"),
            "a key after the flow": (self.HEAD + 'x: ["a"] y: z\n', 7, 'x: ["a"] y: z'),
            "anchor": (self.HEAD.replace("full:", "full: &a") + "other: *a\n", 5, "full: &a"),
            "inline on mapping": ("on: {workflow_call: {}}\n", 1, "on: {workflow_call: {}}"),
            "tab": (self.HEAD + "x:\ty\n", 7, "x:\ty"),
            "second document": (self.HEAD + "---\nname: u\n", 7, "---"),
            "plain scalar continued": (self.HEAD + "x: a\n  b\n", 8, "b"),
        }
        for label, (text, number, shown) in cases.items():
            with self.subTest(label):
                self._write(self.TEST, text)
                problems = bootstrap._undeclared_inputs(self.repo, self._release_body())
                self.assertEqual(problems, [sentence + f" (line {number} is outside the YAML subset: {shown!r})"])

    def test_the_line_named_is_the_first_one_outside_the_subset(self):
        cases = {
            "a refused line after a deeper child": (self.HEAD + "x: a\n  - b\ny: {a: b}\n", 8),
            "a refused line before a character": (self.HEAD + "x: {a: b}\n# a\ttab\n", 7),
            "a deeper child before a character": (self.HEAD + "x: a\n  - b\n# a\ttab\n", 8),
            "a character before a refused line": (self.HEAD + "# a\ttab\nx: {a: b}\n", 7),
            "a character before a deeper child": (self.HEAD + "x: a\x00\ny: b\n  - c\n", 7),
        }
        for label, (text, number) in cases.items():
            with self.subTest(label):
                self.assertEqual(bootstrap._scan_rows(text), (None, number))
        # The first line at which the file stops being readable, found the slow way.
        fragments = [
            "x: a", "  y: b", "  - d", "- e", "-", "k: |", "      text", "", "# c", "x:\ty", "---", "a: {}",
            "a: [b, c]", "a: {b: 1}", "a: &x 1", "on: push", "true: x", "z: \u00a0", "x: [a,", "b]",
            "- [a, b]", "- - a", "x: 'a", "  more text", 'p: ["a", \'b\']', 'p: ["a",', '  "b"]', "y: \x00",
        ]
        import random

        rng = random.Random(2)
        for _ in range(3000):
            lines = [rng.choice(fragments) for _ in range(rng.randint(1, 9))]
            expected = next(
                (n for n in range(1, len(lines) + 1)
                 if bootstrap._structural_lines("\n".join(lines[:n]) + "\n") is None),
                None,
            )
            self.assertEqual(bootstrap._scan_rows("\n".join(lines) + "\n")[1], expected, lines)

    def test_a_refusal_with_no_single_line_to_name_names_none(self):
        sentence = "cannot verify the inputs .github/workflows/test.yml declares; check them by hand"
        for label, text in {
            "on as a block sequence": "on:\n  - push\n  - workflow_call\n",
            "repeated key": self.HEAD + "name: u\n",
            "workflow_call scalar": "on:\n  workflow_call: yes\n",
        }.items():
            with self.subTest(label):
                self._write(self.TEST, text)
                self.assertEqual(bootstrap._undeclared_inputs(self.repo, self._release_body()), [sentence])

    def test_adopt_refuses_with_the_line_and_exits_one(self):
        files = _render("python")
        for rel, text in files.items():
            self._write(rel, text)
        broken = files[self.TEST].replace("python-version-file: .python-version", 'python-version: ["3.11",\n          "3.12"]')
        number = [line.strip() for line in broken.splitlines()].index('python-version: ["3.11",') + 1
        self._write(self.TEST, broken)
        (self.repo / self.RELEASE).unlink()
        self._commit_all()
        action, detail = self._adopt(files)[self.RELEASE]
        self.assertEqual(action, "refused")
        self.assertEqual(
            detail,
            "cannot verify the inputs .github/workflows/test.yml declares; check them by hand"
            f" (line {number} is outside the YAML subset: 'python-version: [\"3.11\",'); fix that, then re-run --adopt",
        )
        self.assertFalse((self.repo / self.RELEASE).exists())
        result = subprocess.run(
            [sys.executable, str(Path(bootstrap.__file__)), "--adopt", str(self.repo), "--type", "python",
             "--non-interactive"],
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn(f"(line {number} is outside the YAML subset", result.stdout)

    def test_the_line_shown_cannot_carry_a_control_character_or_run_long(self):
        for text, shown in (
            (self.HEAD + "x: \x1b[31mred\n", "x: \\x1b[31mred"),
            (self.HEAD + "x: a\x85b\n", "x: a\\x85b"),
            (self.HEAD + "x: a\t\n", "x: a\\t"),
            (self.HEAD + "\u00a0x: a\n", "\\xa0x: a"),
            (self.HEAD + "x: a\u2028b\n", "x: a\\u2028b"),
            (self.HEAD + "x: {" + "a" * 100 + "}\n", "x: {" + "a" * 73 + "..."),
        ):
            with self.subTest(shown[:12]):
                note = bootstrap._outside_subset_note(text)
                self.assertTrue(note.startswith(" (line 7 is outside the YAML subset: '"), note)
                self.assertIn(shown, note)
                self.assertTrue(note.isprintable(), note)
        self.assertEqual(bootstrap._outside_subset_note(self.HEAD), "")
        self.assertEqual(bootstrap._outside_subset_note(None), "")


# A-01: a directory the user cannot search made --check and --adopt crash.
@unittest.skipIf(hasattr(os, "geteuid") and os.geteuid() == 0, "root ignores file permissions")
class AdoptUnreadableDirectoryTests(unittest.TestCase):
    SKILL_DIR = ".agents/skills/verify-external-claims"

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.repo = Path(self._tmp.name) / "sample"
        self.repo.mkdir()
        self.files = _render()
        _git(self.repo, "init", "-q")
        bootstrap.adopt_repository(self.repo, self.files)
        _git(self.repo, "add", "-A")
        _git(self.repo, "commit", "-q", "-m", "init")

    def _chmod(self, rel, mode):
        path = self.repo if rel == "." else self.repo / rel
        path.chmod(mode)
        # Runs before the temporary directory is removed (cleanups run last in, first out).
        self.addCleanup(path.chmod, 0o755)

    def _write(self, rel, text):
        path = self.repo / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)

    def _differing(self):
        report = bootstrap.compare_repository(self.repo, self.files)
        return {rel: row for rel, row in report.items() if row[0] != "same"}

    def _cli(self, flag):
        return subprocess.run(
            [sys.executable, str(Path(bootstrap.__file__)), flag, str(self.repo), "--type", "python"],
            capture_output=True, text=True,
        )

    def test_check_reports_an_unsearchable_skill_folder_instead_of_crashing(self):
        rel = f"{self.SKILL_DIR}/SKILL.md"
        for mode in (0o000, 0o444):  # no access at all; listable but not searchable
            with self.subTest(mode=oct(mode)):
                self._chmod(self.SKILL_DIR, mode)
                differing = self._differing()
                self.assertEqual(list(differing), [rel])
                status, detail = differing[rel]
                self.assertEqual(status, "unreadable")
                self.assertIn(f"Permission denied: {self.SKILL_DIR}", detail)
                result = self._cli("--check")
                self.assertEqual(result.returncode, 1, result.stderr)
                self.assertNotIn("Traceback", result.stderr)
                self.assertIn(f"{'unreadable':<{bootstrap.REPORT_STATUS_WIDTH}} {rel}", result.stdout)
                self.assertIn(f"Permission denied: {self.SKILL_DIR}", result.stdout)
                self._chmod(self.SKILL_DIR, 0o755)

    def test_adopt_refuses_only_the_unsearchable_path_and_does_the_rest(self):
        rel = f"{self.SKILL_DIR}/SKILL.md"
        (self.repo / "CLAUDE.md").unlink()
        self._chmod(self.SKILL_DIR, 0o000)
        result = self._cli("--adopt")
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        refused = [line.split()[1] for line in result.stdout.splitlines() if line.startswith("  refused")]
        self.assertEqual(refused, [rel])
        self.assertIn("wrote    CLAUDE.md", result.stdout)
        self.assertTrue((self.repo / "CLAUDE.md").is_file())
        # Nothing else was touched, and the folder's mode is as it was left.
        self.assertEqual(list(self._differing()), [rel])
        self.assertEqual((self.repo / self.SKILL_DIR).stat().st_mode & 0o777, 0o000)

    def test_unsearchable_repository_owned_folder_is_reported_once(self):
        # One folder holds a subfolder as well, which is looked at first.
        own = {".agents/skills/my-skill": ("SKILL.md", "notes.md", "references/more.md"),
               ".agents/skills/plain-skill": ("SKILL.md", "notes.md")}
        for folder, names in own.items():
            for name in names:
                text = f"---\nname: {Path(folder).name}\n---\n" if name == "SKILL.md" else "Text.\n"
                self._write(f"{folder}/{name}", text)
            self._chmod(folder, 0o444)
        differing = self._differing()
        self.assertEqual(set(differing), set(own))
        for folder in own:
            status, detail = differing[folder]
            self.assertEqual(status, "unreadable")
            self.assertIn("Permission denied", detail)
        actions = bootstrap.adopt_repository(self.repo, self.files)
        self.assertEqual(sorted((action, rel) for action, rel, _ in actions), [("refused", folder) for folder in sorted(own)])

    def test_unreadable_github_folder_covers_the_pull_request_template_and_called_workflows(self):
        self._chmod(".github", 0o000)
        differing = self._differing()
        github = {rel for rel in self.files if rel.startswith(".github/")}
        self.assertEqual(set(differing), github)
        self.assertEqual({status for status, _ in differing.values()}, {"unreadable"})
        for rel, (_, detail) in differing.items():
            self.assertIn("Permission denied: .github", detail, rel)
        workflow = bootstrap.read_stamp(self.files[".github/workflows/release-please.yml"], True)[1]
        self.assertEqual(
            bootstrap._undeclared_inputs(self.repo, workflow),
            ["cannot verify the inputs .github/workflows/test.yml declares; check them by hand"],
        )
        actions = bootstrap.adopt_repository(self.repo, self.files)
        self.assertEqual({action for action, _, _ in actions}, {"refused"})
        self.assertEqual({rel for _, rel, _ in actions}, github)

    def test_unsearchable_folders_stay_unreadable_where_pathlib_swallows_permission_errors(self):
        # Python 3.14 answers False for these on any OSError, as os.path does; CI runs 3.11 and 3.13.
        for name, check in {"is_symlink": os.path.islink, "is_file": os.path.isfile,
                            "exists": os.path.exists, "is_dir": os.path.isdir}.items():
            self.enterContext(unittest.mock.patch.object(Path, name, lambda path, check=check: check(path)))
        skill = f"{self.SKILL_DIR}/SKILL.md"
        own = ".agents/skills/my-skill"
        self._write(f"{own}/SKILL.md", "---\nname: my-skill\n---\n")
        self._write(f"{own}/notes.md", "Notes.\n")
        self._chmod(self.SKILL_DIR, 0o000)
        self._chmod(own, 0o444)
        self._chmod(".github", 0o000)
        differing = self._differing()
        github = {rel for rel in self.files if rel.startswith(".github/")}
        self.assertEqual(set(differing), {skill, own} | github)
        self.assertEqual({status for status, _ in differing.values()}, {"unreadable"})

    def test_own_pr_template_in_a_listable_but_unsearchable_folder_stays_unreadable(self):
        # Python 3.14's Path.is_file() answers False on a permission error, which
        # would report the repository's own docs/pull_request_template.md as absent
        # and let --adopt write the template's copy beside it.
        for name, check in {"is_symlink": os.path.islink, "is_file": os.path.isfile,
                            "exists": os.path.exists, "is_dir": os.path.isdir}.items():
            self.enterContext(unittest.mock.patch.object(Path, name, lambda path, check=check: check(path)))
        (self.repo / bootstrap.PR_TEMPLATE).unlink()
        self._write("docs/pull_request_template.md", "Own template.\n")
        _git(self.repo, "add", "-A")
        _git(self.repo, "commit", "-q", "-m", "own template")
        self._chmod("docs", 0o444)
        differing = self._differing()
        self.assertEqual(differing[bootstrap.PR_TEMPLATE][0], "unreadable")
        self.assertIn("docs", differing[bootstrap.PR_TEMPLATE][1])
        actions = bootstrap.adopt_repository(self.repo, self.files)
        self.assertEqual([action for action, rel, _ in actions if rel == bootstrap.PR_TEMPLATE], ["refused"])
        self.assertFalse((self.repo / bootstrap.PR_TEMPLATE).exists())

    def test_unsearchable_claude_folder_covers_the_skill_mirrors(self):
        self._chmod(".claude", 0o000)
        links = bootstrap._links_for_files(self.files)
        differing = self._differing()
        self.assertEqual({differing[rel][0] for rel in links}, {"unreadable"})
        self.assertEqual({status for status, _ in differing.values()}, {"unreadable"})
        self.assertTrue({".claude/skills", ".claude/agents"} <= set(differing))
        actions = bootstrap.adopt_repository(self.repo, self.files)
        self.assertEqual({action for action, _, _ in actions}, {"refused"})
        self.assertEqual({rel for _, rel, _ in actions}, set(differing))

    def test_screenshot_detection_treats_an_unsearchable_path_as_not_the_templates(self):
        for rel in bootstrap.SCREENSHOT_FILES:
            with self.subTest(rel=rel):
                parent = Path(rel).parent.as_posix()
                (self.repo / parent).mkdir(parents=True, exist_ok=True)
                self._chmod(parent, 0o000)
                self.assertFalse(bootstrap._template_screenshot_file(self.repo, rel, "nextjs"))
                self._chmod(parent, 0o755)

    def test_unsearchable_repository_root_does_not_crash_the_report(self):
        report = {"AGENTS.md": ("unreadable", "PermissionError: Permission denied")}
        cfg = {"repo_type": "python"}
        self._chmod(".", 0o444)
        self.assertEqual(bootstrap._retired_section_text(self.repo, [("retired", "## Old")]), {})
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertFalse(bootstrap.print_repository_report(self.repo, cfg, report))
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertFalse(bootstrap.print_repository_report(
                self.repo, cfg, bootstrap.compare_repository(self.repo, self.files)))

    # R1-01: with no template in .github, the search for the repository's own
    # lists docs, and the row for the generated template has to name that folder.
    def test_unsearchable_docs_folder_is_named_when_the_pull_request_template_is_absent(self):
        rel = ".github/pull_request_template.md"
        _git(self.repo, "rm", "-q", rel)
        _git(self.repo, "commit", "-q", "-m", "drop the template")
        self._chmod("docs", 0o000)
        status, detail = self._differing()[rel]
        self.assertEqual((status, detail), ("unreadable", "PermissionError: Permission denied: docs"))
        result = self._cli("--check")
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        self.assertIn(f"{'unreadable':<{bootstrap.REPORT_STATUS_WIDTH}} {rel}\n      PermissionError: Permission denied: docs\n", result.stdout)
        result = self._cli("--adopt")
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        line = next(line for line in result.stdout.splitlines() if line.startswith(f"  refused  {rel}"))
        self.assertTrue(line.endswith("PermissionError: Permission denied: docs"), line)
        self.assertFalse((self.repo / rel).exists())

    # R1-Q1: a filesystem that gives no file type in a listing (DT_UNKNOWN) makes
    # DirEntry.is_symlink() ask lstat, which fails in a folder that cannot be searched.
    def test_a_directory_entry_that_needs_lstat_makes_its_folder_unreadable_not_a_crash(self):
        real = os.DirEntry.is_symlink

        def is_symlink(entry):
            if entry.name == "extra":
                raise PermissionError(errno.EACCES, "Permission denied", entry.path)
            return real(entry)

        for base in (".agents/skills", ".claude/skills"):
            with self.subTest(base=base):
                link = self.repo / base / "extra"
                link.symlink_to(os.path.relpath(self.repo / "docs", link.parent))
                try:
                    self.assertEqual(self._differing(), {})
                    with unittest.mock.patch.object(os.DirEntry, "is_symlink", is_symlink):
                        self.assertEqual(
                            self._differing(), {base: ("unreadable", "PermissionError: Permission denied")})
                        actions = bootstrap.adopt_repository(self.repo, self.files)
                    self.assertEqual([(action, rel) for action, rel, _ in actions], [("refused", base)])
                finally:
                    link.unlink()


class AdoptOrphanTrackingTests(unittest.TestCase):
    # A-03 and A-11 of the 2026-10-21 assessment: --adopt deleted an orphaned
    # file git does not track, and left an emptied skill folder and its mirror.
    ORPHAN = ".claude/agents/old-reviewer.md"
    SKILL = ".agents/skills/old/SKILL.md"
    MIRROR = ".claude/skills/old"

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.repo = Path(self._tmp.name) / "sample"
        self.repo.mkdir()
        self.files = _render()

    def _write(self, rel, text):
        path = self.repo / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)

    def _commit_all(self):
        _git(self.repo, "init", "-q")
        _git(self.repo, "add", "-A")
        _git(self.repo, "commit", "-q", "--allow-empty", "-m", "init")

    def _rows(self):
        return {rel: (action, detail) for action, rel, detail in bootstrap.adopt_repository(self.repo, self.files)}

    def _orphan_skill_with_mirror(self):
        self._write(self.SKILL, bootstrap.stamp("# Old\n"))
        (self.repo / ".claude/skills").mkdir(parents=True, exist_ok=True)
        (self.repo / self.MIRROR).symlink_to("../../.agents/skills/old")

    def test_untracked_orphan_is_refused(self):
        self._commit_all()
        self._write(self.ORPHAN, self.files[".claude/agents/fresh-eyes-reviewer.md"])
        self.assertEqual(bootstrap.compare_repository(self.repo, self.files)[self.ORPHAN][0], "orphaned")
        action, detail = self._rows()[self.ORPHAN]
        self.assertEqual(action, "refused")
        self.assertIn("not tracked by git", detail)
        self.assertTrue((self.repo / self.ORPHAN).is_file())

    def test_untracked_orphan_makes_the_command_exit_1_and_keeps_the_file(self):
        bootstrap.adopt_repository(self.repo, self.files)
        self._commit_all()
        self._write(self.ORPHAN, self.files[".claude/agents/fresh-eyes-reviewer.md"])
        result = subprocess.run(
            [sys.executable, str(Path(bootstrap.__file__)), "--adopt", str(self.repo),
             "--type", "python", "--non-interactive"], capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertRegex(result.stdout, rf"refused\s+{re.escape(self.ORPHAN)}")
        self.assertNotRegex(result.stdout, r"(?m)^\s*deleted ")
        self.assertTrue((self.repo / self.ORPHAN).is_file())

    def test_orphan_outside_a_git_repository_is_refused(self):
        if bootstrap._has_git_marker(self.repo):
            self.skipTest("the temporary directory sits inside a git repository")
        self._write(self.ORPHAN, self.files[".claude/agents/fresh-eyes-reviewer.md"])
        action, detail = self._rows()[self.ORPHAN]
        self.assertEqual(action, "refused")
        self.assertIn("not tracked by git", detail)
        self.assertTrue((self.repo / self.ORPHAN).is_file())

    def test_orphan_added_to_the_index_but_not_committed_is_refused(self):
        self._commit_all()
        self._write(self.ORPHAN, self.files[".claude/agents/fresh-eyes-reviewer.md"])
        _git(self.repo, "add", self.ORPHAN)
        action, detail = self._rows()[self.ORPHAN]
        self.assertEqual(action, "refused")
        self.assertIn("uncommitted or staged", detail)
        self.assertTrue((self.repo / self.ORPHAN).is_file())

    def test_tracked_clean_orphan_is_still_deleted(self):
        self._write(self.ORPHAN, self.files[".claude/agents/fresh-eyes-reviewer.md"])
        self._commit_all()
        self.assertEqual(self._rows()[self.ORPHAN][0], "deleted")
        self.assertFalse((self.repo / self.ORPHAN).exists())

    def test_untracked_dangling_mirror_is_refused(self):
        self._commit_all()
        (self.repo / ".claude/skills").mkdir(parents=True)
        (self.repo / self.MIRROR).symlink_to("../../.agents/skills/old")
        action, detail = self._rows()[self.MIRROR]
        self.assertEqual(action, "refused")
        self.assertIn("not tracked by git", detail)
        self.assertTrue((self.repo / self.MIRROR).is_symlink())

    def test_deleting_an_orphaned_skill_removes_its_folder_and_mirror_in_one_run(self):
        self._orphan_skill_with_mirror()
        self._commit_all()
        rows = self._rows()
        self.assertEqual(rows[self.SKILL][0], "deleted")
        self.assertEqual(rows[self.MIRROR][0], "deleted")
        self.assertFalse((self.repo / ".agents/skills/old").exists())
        self.assertFalse(os.path.lexists(self.repo / self.MIRROR))
        report = bootstrap.compare_repository(self.repo, self.files)
        self.assertEqual({rel for rel, (status, _) in report.items() if status in ("orphaned", "dangling")}, set())

    def test_nested_orphaned_skill_removes_every_emptied_folder(self):
        nested = ".agents/skills/old/nested/SKILL.md"
        self._write(nested, bootstrap.stamp("# Old\n"))
        (self.repo / ".claude/skills").mkdir(parents=True)
        (self.repo / self.MIRROR).symlink_to("../../.agents/skills/old")
        self._commit_all()
        rows = self._rows()
        self.assertEqual(rows[nested][0], "deleted")
        self.assertEqual(rows[self.MIRROR][0], "deleted")
        self.assertFalse((self.repo / ".agents/skills/old").exists())

    def test_skill_folder_that_still_holds_files_keeps_its_folder_and_mirror(self):
        self._orphan_skill_with_mirror()
        self._write(".agents/skills/old/notes.md", "Repository notes.\n")
        self._commit_all()
        rows = self._rows()
        self.assertEqual(rows[self.SKILL][0], "deleted")
        self.assertNotIn(self.MIRROR, rows)
        self.assertEqual((self.repo / ".agents/skills/old/notes.md").read_text(), "Repository notes.\n")
        self.assertTrue((self.repo / self.MIRROR).is_symlink())

    def test_untracked_mirror_of_a_deleted_orphaned_skill_is_refused_not_deleted(self):
        self._write(self.SKILL, bootstrap.stamp("# Old\n"))
        self._commit_all()
        (self.repo / ".claude/skills").mkdir(parents=True)
        (self.repo / self.MIRROR).symlink_to("../../.agents/skills/old")
        rows = self._rows()
        self.assertEqual(rows[self.SKILL][0], "deleted")
        self.assertFalse((self.repo / ".agents/skills/old").exists())
        self.assertEqual(rows[self.MIRROR][0], "refused")
        self.assertIn("not tracked by git", rows[self.MIRROR][1])
        self.assertTrue((self.repo / self.MIRROR).is_symlink())

    def test_refused_orphaned_skill_keeps_its_folder_and_mirror(self):
        self._orphan_skill_with_mirror()
        self._commit_all()
        self._write(self.SKILL, bootstrap.stamp("# Old\n") + "Local edit.\n")
        rows = self._rows()
        self.assertEqual(rows[self.SKILL][0], "refused")
        self.assertNotIn(self.MIRROR, rows)
        self.assertTrue((self.repo / self.SKILL).is_file())
        self.assertTrue((self.repo / self.MIRROR).is_symlink())

    def test_untracked_symlink_that_is_not_a_mirror_keeps_its_shape_refusal(self):
        self._commit_all()
        (self.repo / ".claude/skills").mkdir(parents=True)
        (self.repo / ".claude/skills/elsewhere").symlink_to("../../no/such/place")
        action, detail = self._rows()[".claude/skills/elsewhere"]
        self.assertEqual(action, "refused")
        self.assertIn("is not a skill mirror", detail)
        self.assertTrue((self.repo / ".claude/skills/elsewhere").is_symlink())

    def _snapshot(self):
        """Every path under the repository except .git, links not followed."""
        found = set()
        for directory, dirs, names in os.walk(self.repo):
            dirs[:] = [d for d in dirs if d != ".git"]
            found.update(Path(directory, name).relative_to(self.repo).as_posix() for name in dirs + names)
        return found

    def test_cleanup_leaves_empty_directories_this_run_did_not_empty(self):
        self._orphan_skill_with_mirror()
        mine = self.repo / ".agents/skills/mine-empty"
        mine.mkdir(parents=True)
        self._commit_all()
        rows = self._rows()
        self.assertEqual(rows[self.SKILL][0], "deleted")
        self.assertFalse((self.repo / ".agents/skills/old").exists())
        self.assertTrue(mine.is_dir())
        self.assertNotIn(".agents/skills/mine-empty", rows)

    def test_orphaned_skill_folder_holding_an_empty_directory_is_kept_with_its_mirror(self):
        self._orphan_skill_with_mirror()
        (self.repo / ".agents/skills/old/references").mkdir()
        self._commit_all()
        rows = self._rows()
        self.assertEqual(rows[self.SKILL][0], "deleted")
        self.assertNotIn(self.MIRROR, rows)
        self.assertTrue((self.repo / ".agents/skills/old/references").is_dir())
        self.assertTrue((self.repo / self.MIRROR).is_symlink())

    def test_cleanup_never_removes_a_directory_through_a_symlink(self):
        outside = Path(self._tmp.name) / "outside"
        (outside / "skills/old").mkdir(parents=True)
        deleted = [("deleted", self.SKILL, "")]
        with self.subTest("symlinked skill folder"):
            (self.repo / ".agents/skills").mkdir(parents=True)
            (self.repo / ".agents/skills/old").symlink_to(outside / "skills/old")
            self.assertEqual(bootstrap._adopt_emptied_skills(self.repo, deleted, {}, {}), [])
            self.assertTrue((self.repo / ".agents/skills/old").is_symlink())
            self.assertTrue((outside / "skills/old").is_dir())
        with self.subTest("symlinked parent"):
            shutil.rmtree(self.repo / ".agents")
            (self.repo / ".agents").symlink_to(outside)
            self.assertEqual(bootstrap._adopt_emptied_skills(self.repo, deleted, {}, {}), [])
            self.assertTrue((self.repo / ".agents").is_symlink())
            self.assertTrue((outside / "skills/old").is_dir())

    def _unremovable_skill_folder(self):
        """An orphaned skill and its mirror under a skills folder this user cannot write to.

        SKILL.md can be deleted, because the skill's own folder is writable,
        but that folder cannot then be unlinked from its read-only parent.
        Returns the read-only parent.
        """
        bootstrap.adopt_repository(self.repo, self.files)
        self._orphan_skill_with_mirror()
        self._commit_all()
        skills = self.repo / ".agents/skills"
        skills.chmod(0o555)
        self.addCleanup(skills.chmod, 0o755)
        return skills

    @unittest.skipIf(hasattr(os, "geteuid") and os.geteuid() == 0, "root ignores directory permissions")
    def test_emptied_folder_that_cannot_be_removed_is_refused_and_keeps_its_mirror(self):
        self._unremovable_skill_folder()
        rows = self._rows()
        self.assertEqual(set(rows), {self.SKILL, ".agents/skills/old"})
        self.assertEqual(rows[self.SKILL][0], "deleted")
        action, detail = rows[".agents/skills/old"]
        self.assertEqual(action, "refused")
        self.assertRegex(
            detail,
            r"^PermissionError: .*; folder left in place, so the \.claude/skills mirror of its skill stays; "
            r"remove the emptied folders by hand, then re-run --adopt to delete the mirror$",
        )
        self.assertEqual(list((self.repo / ".agents/skills/old").iterdir()), [])
        self.assertTrue((self.repo / self.MIRROR).is_symlink())

    @unittest.skipIf(hasattr(os, "geteuid") and os.geteuid() == 0, "root ignores directory permissions")
    def test_command_exits_1_for_a_folder_it_cannot_remove_and_finishes_once_it_is_cleared(self):
        skills = self._unremovable_skill_folder()
        old, mirror = self.repo / ".agents/skills/old", self.repo / self.MIRROR

        def adopt():
            return subprocess.run(
                [sys.executable, str(Path(bootstrap.__file__)), "--adopt", str(self.repo),
                 "--type", "python", "--non-interactive"], capture_output=True, text=True,
            )

        result = adopt()
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertRegex(result.stdout, r"refused\s+\.agents/skills/old\s")
        self.assertTrue(old.is_dir())
        self.assertTrue(mirror.is_symlink())
        # Making the parent writable is not enough: the skill's file is gone, so a
        # second run has nothing to retry and leaves the folder and mirror as they are.
        skills.chmod(0o755)
        result = adopt()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertTrue(old.is_dir())
        self.assertTrue(mirror.is_symlink())
        # The documented remedy: delete the empty folder by hand.
        old.rmdir()
        result = adopt()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertRegex(result.stdout, rf"deleted\s+{re.escape(self.MIRROR)}")
        self.assertFalse(os.path.lexists(mirror))

    @unittest.skipIf(hasattr(os, "geteuid") and os.geteuid() == 0, "root ignores directory permissions")
    def test_one_unremovable_folder_does_not_stop_the_cleanup_of_the_others(self):
        bootstrap.adopt_repository(self.repo, self.files)
        for name, skill in (("z", "z/n/SKILL.md"), ("b", "b/SKILL.md"), ("c", "c/SKILL.md")):
            self._write(f".agents/skills/{skill}", bootstrap.stamp("# Old\n"))
            (self.repo / ".claude/skills" / name).symlink_to(f"../../.agents/skills/{name}")
        self._commit_all()
        # z sorts last, so its folder is tried first
        locked = self.repo / ".agents/skills/z"
        locked.chmod(0o555)  # z/n can be emptied but not unlinked from z
        self.addCleanup(locked.chmod, 0o755)
        rows = self._rows()
        self.assertEqual(rows[".agents/skills/z/n"][0], "refused")
        for name in ("b", "c"):
            self.assertEqual(rows[f".claude/skills/{name}"][0], "deleted")
            self.assertFalse((self.repo / ".agents/skills" / name).exists())
            self.assertFalse(os.path.lexists(self.repo / ".claude/skills" / name))
        self.assertNotIn(".claude/skills/z", rows)
        self.assertTrue((self.repo / ".agents/skills/z/n").is_dir())
        self.assertTrue((self.repo / ".claude/skills/z").is_symlink())

    def test_check_leaves_an_orphaned_skill_its_folder_and_mirror(self):
        self._orphan_skill_with_mirror()
        self._commit_all()
        before = self._snapshot()
        result = subprocess.run(
            [sys.executable, str(Path(bootstrap.__file__)), "--check", str(self.repo), "--type", "python"],
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn("orphaned", result.stdout)
        self.assertEqual(self._snapshot(), before)
        self.assertEqual(bootstrap.compare_repository(self.repo, self.files)[self.SKILL][0], "orphaned")


# Finding A-04: text under a duplicated generated heading was dropped by a rebuild.
class AgentsDuplicateHeadingTests(unittest.TestCase):
    RULE = "Local commit rule hidden in a duplicate section."
    DUPLICATE = f"## Commits\n\n{RULE}\n\n"
    ROW = ("local", "(duplicate generated heading: ## Commits)")

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.repo = Path(self._tmp.name) / "sample"
        self.repo.mkdir()
        self.files = _render()

    def _commit(self, agents):
        (self.repo / "AGENTS.md").write_text(agents)
        _git(self.repo, "init", "-q")
        _git(self.repo, "add", "-A")
        _git(self.repo, "commit", "-q", "-m", "init")

    def _duplicated(self):
        agents = self.files["AGENTS.md"].replace("\n## Branches\n", "\n" + self.DUPLICATE + "## Branches\n", 1)
        self.assertNotEqual(agents, self.files["AGENTS.md"])
        return agents

    def test_check_reports_the_duplicate_as_local(self):
        agents = self._duplicated()
        self._commit(agents)
        report = bootstrap.compare_repository(self.repo, self.files)
        status, rows = report["AGENTS.md"]
        self.assertEqual(status, "differs")
        self.assertIn(("differs", "## Commits"), rows)
        self.assertIn(("differs", "(order of generated sections)"), rows)
        self.assertIn(self.ROW, rows)
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            aligned = bootstrap.print_repository_report(self.repo, {"repo_type": "python"}, report)
        self.assertFalse(aligned)
        self.assertIn(
            "      local    (duplicate generated heading: ## Commits)  \u2192 move under ## Project specifics\n",
            output.getvalue(),
        )
        self.assertEqual((self.repo / "AGENTS.md").read_text(), agents)

    def test_adopt_refuses_the_rebuild_with_and_without_replacing_generated_sections(self):
        agents = self._duplicated()
        self._commit(agents)
        for replace_generated in (False, True):
            with self.subTest(replace_generated=replace_generated), \
                    unittest.mock.patch.object(bootstrap, "rebuild_agents", side_effect=AssertionError("rebuilt")):
                actions = bootstrap.adopt_repository(
                    self.repo, self.files, replace_generated=replace_generated, confirm=lambda _: True,
                )
                action, _, detail = next(a for a in actions if a[1] == "AGENTS.md")
                self.assertEqual(action, "refused")
                self.assertIn("fix this structure, or move it under ## Project specifics, first", detail)
                self.assertIn(self.ROW[1], detail)
                self.assertEqual((self.repo / "AGENTS.md").read_text(), agents)

    def test_command_line_adopt_exits_1_and_keeps_the_file(self):
        agents = self._duplicated()
        self._commit(agents)
        for flags in ((), ("--replace-generated-sections",)):
            with self.subTest(flags=flags):
                result = subprocess.run(
                    [sys.executable, str(Path(bootstrap.__file__)), "--adopt", str(self.repo),
                     "--type", "python", "--non-interactive", *flags],
                    capture_output=True, text=True,
                )
                self.assertEqual(result.returncode, 1, result.stdout)
                self.assertIn("refused  AGENTS.md", result.stdout)
                self.assertIn(self.ROW[1], result.stdout)
                self.assertNotIn("updated  AGENTS.md", result.stdout)
                self.assertEqual((self.repo / "AGENTS.md").read_text(), agents)

    def test_moving_the_duplicate_under_project_specifics_lets_the_rebuild_run(self):
        generated, owned = bootstrap._split_project_specifics(self.files["AGENTS.md"])
        # The file also lacks a generated section, so there is something to rebuild.
        start = generated.index("## Preservation and destructive operations")
        end = generated.index("## Definition of done")
        agents = generated[:start] + generated[end:] + owned + f"\n### Moved\n\n{self.RULE}\n"
        self.assertNotIn(self.ROW, bootstrap.compare_agents(self.files["AGENTS.md"], agents))
        self._commit(agents)
        actions = bootstrap.adopt_repository(self.repo, self.files)
        self.assertEqual(next(a for a in actions if a[1] == "AGENTS.md")[0], "updated")
        rebuilt = (self.repo / "AGENTS.md").read_text()
        self.assertIn(self.RULE, rebuilt)
        self.assertEqual(rebuilt.count("\n## Commits\n"), 1)

    def test_a_file_without_a_duplicate_still_rebuilds(self):
        generated, owned = bootstrap._split_project_specifics(self.files["AGENTS.md"])
        edited = generated.replace("## Commits\n\n", "## Commits\n\nLocal edit.\n\n", 1)
        self.assertNotEqual(edited, generated)
        self._commit(edited + owned)
        rows = bootstrap.compare_agents(self.files["AGENTS.md"], edited + owned)
        self.assertIn(("differs", "## Commits"), rows)
        self.assertFalse([row for row in rows if row[0] == "local"], rows)
        actions = bootstrap.adopt_repository(self.repo, self.files, replace_generated=True, confirm=lambda _: True)
        action, _, detail = next(a for a in actions if a[1] == "AGENTS.md")
        self.assertEqual(action, "updated")
        self.assertIn("replaced: ## Commits", detail)
        self.assertEqual((self.repo / "AGENTS.md").read_text(), self.files["AGENTS.md"])

    def test_no_repository_type_renders_a_duplicate_generated_heading(self):
        for repo_type in bootstrap.TEMPLATE_SKILLS:
            with self.subTest(repo_type):
                agents = _render(repo_type)["AGENTS.md"]
                self.assertEqual({status for status, _ in bootstrap.compare_agents(agents, agents)}, {"same"})


class NextjsAgentRulesBlockTests(unittest.TestCase):
    # What `next dev` writes into AGENTS.md: buildAgentRulesBlock() in
    # dist/server/lib/generate-agent-files.js of next@16.4.0 to 16.4.2 and
    # 16.5.0-canary.21 (https://unpkg.com/next@16.4.2/dist/server/lib/generate-agent-files.js,
    # checked 2026-10-22). Next.js 16.3.x (16.3.8 is the last) writes the same
    # text with a level-1 heading. `next dev` rewrites any block that differs
    # by a character, so the template carries the text verbatim.
    BLOCK = (
        "<!-- BEGIN:nextjs-agent-rules -->\n\n"
        "## This is NOT the Next.js you know\n\n"
        "This version has breaking changes \u2014 APIs, conventions, and file structure may all "
        "differ from your training data. Read the relevant guide in `node_modules/next/dist/docs/` "
        "(resolved from this file's directory; in monorepos the `next` package may not be visible "
        "from the repo root) before writing any code. Heed deprecation notices.\n\n"
        "This block is written and re-added by `next dev` \u2014 verify at "
        "`node_modules/next/dist/server/lib/generate-agent-files.js`. Removing it from a diff only "
        "re-creates the uncommitted change; committing it with your work keeps the tree clean.\n\n"
        "<!-- END:nextjs-agent-rules -->"
    )
    BLOCK_16_3 = BLOCK.replace("\n## This is NOT", "\n# This is NOT", 1)

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.repo = Path(self._tmp.name) / "sample"
        self.repo.mkdir()

    def test_the_template_block_is_the_text_next_16_4_writes(self):
        self.assertNotEqual(self.BLOCK, self.BLOCK_16_3)
        for screenshots in (False, True):
            with self.subTest(screenshots=screenshots):
                agents = _render("nextjs", screenshots=screenshots)["AGENTS.md"]
                self.assertEqual(bootstrap._nextjs_rules_block(agents), self.BLOCK)
                self.assertTrue(agents.startswith(self.BLOCK + "\n\n# This project uses the App Router\n"))

    def test_a_block_with_the_16_3_heading_is_not_compared_or_rewritten(self):
        files = _render("nextjs")
        mine = files["AGENTS.md"].replace(self.BLOCK, self.BLOCK_16_3, 1)
        self.assertNotEqual(mine, files["AGENTS.md"])
        rows = bootstrap.compare_agents(files["AGENTS.md"], mine)
        self.assertTrue(all(status == "same" for status, _ in rows), rows)
        self.assertEqual(bootstrap.rebuild_agents(files["AGENTS.md"], mine), mine)
        (self.repo / "AGENTS.md").write_text(mine)
        _git(self.repo, "init", "-q")
        _git(self.repo, "add", "-A")
        _git(self.repo, "commit", "-q", "-m", "init")
        self.assertEqual(bootstrap.compare_repository(self.repo, files)["AGENTS.md"][0], "same")
        bootstrap.adopt_repository(self.repo, files)
        self.assertEqual((self.repo / "AGENTS.md").read_text(), mine)


if __name__ == "__main__":
    unittest.main()
