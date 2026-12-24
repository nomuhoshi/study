# Physics / 数学 学习记录

遗忘假设：不复习的话约 2 周后只剩 ~10%。复习节点：第 1 天、第 3 天、第 7 天、第 14 天。

## 掌握情况

| 日期 | 知识点 | 来源 | 当前掌握 | 复习日 |
|---|---|---|---|---|
| 2026-10-23 | 连续时间力学系（dynamical system）：$\dot{\mathbf{x}} = \mathbf{f}(t,\mathbf{x})$、状态向量、线性系 $\dot{\mathbf{x}} = A\mathbf{x}$、非线性系；二阶方程化为一阶方程组（弹簧、单摆） | 课程讲义 slide「連続時間力学系とは」 | 初学，看不懂 → 已讲解 | 10-24, 10-26, 10-30, 11-06 |
| 2026-12-15 | 晶体管三端电流：发射极电流（エミッタ電流）$I_E = I_B + I_C$，$I_C = \beta I_B$ | 用户提问 | 问术语含义 → 已讲解，未做题检验 | 12-16, 12-18, 12-22, 12-29 |
| 2026-12-21 | 复变函数：用留数定理算实积分（$\int f(x)\cos x\,dx$、$\int_0^\infty f(x)\log x\,dx$，偶函数 $f$） | 複素関数論演習 第13回 | 只要了答案，未独立做题，掌握未确认 | 12-22, 12-24, 12-28, 2027-01-04 |
| 2026-12-24 | 统计力学：Wilson 比（自由费米气体 $R_w=1$）；BEC 判断与凝聚比例（$D\propto\varepsilon^2$） | LETUS 小测 2 题 | 只看了讲解，未独立做题，掌握未确认 | 12-25, 12-27, 12-31, 2027-01-07 |

## 知识点笔记

### 2026-10-23 連続時間力学系
- 状态向量 $\mathbf{x} = (x_1, \dots, x_n)$：描述系统"此刻全部状态"的一组数（如位置+速度）。
- 力学系 = 规则 $\dot{\mathbf{x}} = \mathbf{f}(t,\mathbf{x})$：给出当前状态，就知道状态怎么变。
- 线性系：$\mathbf{f} = A\mathbf{x}$，$A$ 是 $n\times n$ 常数矩阵；每个 $\dot{x}_i$ 只是 $x_j$ 的一次式，无 $x^2$、$\sin x$、$x_1x_2$。
- 关键技巧：二阶方程 $m\ddot{x} = -kx$ → 令 $x_1 = x,\ x_2 = \dot{x}$ → $\dot{x}_1 = x_2,\ \dot{x}_2 = -(k/m)x_1$ → $A = \begin{pmatrix}0 & 1\\ -k/m & 0\end{pmatrix}$。
- 非线性例：单摆 $\dot{x}_2 = -(g/l)\sin x_1$（含 $\sin$）。

### 2026-12-15 エミッタ電流（发射极电流）
- 三端：E 发射极（エミッタ）、B 基极（ベース）、C 集电极（コレクタ）。
- NPN：发射极向基区注入电子；基区很薄，绝大部分被集电极收走，少量在基区复合。
- 电荷守恒：$I_E = I_B + I_C$。放大区：$I_C = \beta I_B$，$I_E = (\beta+1)I_B$，$\alpha = I_C/I_E = \beta/(\beta+1)$。
- 常规电流方向：NPN 从发射极流出，PNP 从发射极流入。
- 自测题：$I_B = 20\,\mu$A，$I_C = 1.98$ mA，求 $I_E,\ \beta,\ \alpha$。

### 2026-12-21 留数定理算实积分（複素関数論演習 第13回）
- 结果 3-1：$\int_{-\infty}^{\infty} f(x)\cos x\,dx = -2\pi\,\mathrm{Im}\sum_{上半平面}\mathrm{Res}[f(z)e^{iz}]$
- 结果 4-1（$f$ 为偶函数）：$\int_0^\infty f(x)\log x\,dx = -\pi\,\mathrm{Im}\sum_{上半平面}\mathrm{Res}[f(z)\log z]$
- 1 阶极点：$\mathrm{Res}[P/Q, a] = P(a)/Q'(a)$；2 阶极点：$\mathrm{Res}[g, a] = \lim_{z\to a}\frac{d}{dz}\{(z-a)^2 g(z)\}$
- 自测（原题）：
  1. $\int_{-\infty}^{\infty}\frac{\cos x}{x^2+\pi^2}dx$
  2. $\int_{-\infty}^{\infty}\frac{\cos x}{(x^2+9)^2}dx$
  3. $\int_0^\infty\frac{(-x^2+80)\log x}{(x^2+16)(x^2+64)}dx$
  4. $\int_0^\infty\frac{x^2\log x}{x^4+4}dx$
- 答案：(1) $e^{-\pi}$ (2) $2\pi/(27e^3)$ (3) $-\pi\log 2/16$ (4) $\pi(\pi+2\log 2)/16$

### 2026-12-24 Wilson 比与 BEC（統計力学 LETUS 小测）
- 直接记住：$\gamma=\frac{\pi^2}{3}k_B^2D(\varepsilon_F)$，$\chi=\mu_B^2D(\varepsilon_F)$（$D$ 含两种自旋）→ $R_w=\frac{\pi^2k_B^2\chi}{3\mu_B^2\gamma}=1$。偏离 1 说明电子间有相互作用。
- BEC 判断：$\mu=0$ 时激发态粒子数积分有限 → 发生；发散 → 不发生。
- $D\propto\varepsilon^a$：$a>0$ 才有 BEC，$N_0/N=1-(T/T_c)^{a+1}$。
- 自测：
  1. $D(\varepsilon)$ 为什么会在 $R_w$ 里约掉？
  2. $D\propto\varepsilon^2$、$T=T_c/2$ 时，$N_0/N$ 是多少？
  3. 二维自由粒子（$D$ 为常数）有没有 BEC？为什么？
- 答案：(1) $\gamma$ 和 $\chi$ 都正比于 $D(\varepsilon_F)$ (2) $7/8$ (3) 没有，积分在 $\varepsilon\to0$ 处对数发散
