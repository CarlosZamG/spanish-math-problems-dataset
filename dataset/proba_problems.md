1.

Sean $A$ y $B$ eventos con probabilidades $\mathbb{P}(A) = \dfrac{3}{4}$ y $\mathbb{P}(B) = \dfrac{1}{3}$.  
   Muestra que 

   $$
   \dfrac{1}{12} \leq \mathbb{P}(A \cap B) \leq \dfrac{1}{3},
   $$  

   y da ejemplos para mostrar que ambos extremos son posibles.  
   Encuentra cotas correspondientes para $\mathbb{P}(A \cup B)$.

---
2.

Se lanza repetidamente una moneda justa.  
   Muestra que, con probabilidad uno, eventualmente aparecerá una cara.  
   Muestra de manera similar que cualquier secuencia finita dada de caras y cruces ocurre eventualmente con probabilidad uno.  
   Explica la conexión con la Ley de Murphy.

---
3.

Seis tazas y platillos vienen en pares: hay dos tazas y platillos rojos, dos blancos y dos con estrellas.  
   Si las tazas se colocan al azar sobre los platillos (una por cada uno), encuentra la probabilidad de que ninguna taza quede sobre un platillo del mismo patrón.

---
4.

Sean $A_1, A_2, \ldots, A_n$ eventos donde $n \ge 2$, y prueba que

$$
\mathbb{P}\left( \bigcup_{i=1}^n A_i \right)
= \sum_i \mathbb{P}(A_i)
- \sum_{i<j} \mathbb{P}(A_i \cap A_j)
+ \sum_{i<j<k} \mathbb{P}(A_i \cap A_j \cap A_k)
- \cdots
+ (-1)^{\,n+1}\mathbb{P}(A_1 \cap A_2 \cap \cdots \cap A_n).
$$

---
5.

Sean $A_r$, $r \ge 1$, eventos tales que $\mathbb{P}(A_r) = 1$ para todo $r$.  
   Muestra que
   
   $$\mathbb{P}\!\left(\bigcap_{r=1}^{\infty} A_r\right) = 1.$$

---
6.

Se sabe que al menos uno de los eventos $A_r$, $1 \le r \le n$, es seguro que ocurra, pero con certeza no ocurren más de dos.  
   Si $\mathbb{P}(A_r) = p$ y $\mathbb{P}(A_r \cap A_s) = q$, $r \ne s$, muestra que  
   
   $$p \ge \frac{1}{n} \quad \text{y} \quad q \le \frac{2}{n}.$$

---
7.

Se sabe que al menos uno, pero no más de tres, de los eventos $A_r$, $1 \le r \le n$, ocurre, donde $n \ge 3$.  
   La probabilidad de que ocurran al menos dos es $\dfrac{1}{2}$.  
   Si $\mathbb{P}(A_r) = p$, $\mathbb{P}(A_r \cap A_s) = q$, $r \ne s$, y  
   $\mathbb{P}(A_r \cap A_s \cap A_t) = x$, $r < s < t$, muestra que
   
   $$p \ge \frac{3}{2n}, \quad \text{y} \quad q \le \frac{4}{n}.$$


---
8.

Prueba que

   $$\mathbb{P}(A \mid B) = \frac{\mathbb{P}(B \mid A)\mathbb{P}(A)}{\mathbb{P}(B)}$$

   siempre que $\mathbb{P}(A)\mathbb{P}(B) \ne 0$.  
   Muestra que, si $\mathbb{P}(A \mid B) > \mathbb{P}(A)$, entonces $\mathbb{P}(B \mid A) > \mathbb{P}(B)$.

---
9.

Para eventos $A_1, A_2, \ldots, A_n$ que satisfacen $\mathbb{P}(A_1 \cap A_2 \cap \cdots \cap A_{n-1}) > 0$, prueba que

   $$
   \mathbb{P}(A_1 \cap A_2 \cap \cdots \cap A_n)
   = \mathbb{P}(A_1)\mathbb{P}(A_2 \mid A_1)\mathbb{P}(A_3 \mid A_1 \cap A_2)\cdots \mathbb{P}(A_n \mid A_1 \cap A_2 \cap \cdots \cap A_{n-1}).
   $$

---
10.

Un hombre posee cinco monedas, dos de las cuales son de doble cara (ambas caras son águilas), una es de doble sello (ambas caras son soles), y dos son normales.  
   Cierra los ojos, elige una moneda al azar y la lanza. ¿Cuál es la probabilidad de que la cara inferior de la moneda sea águila?

   Abre los ojos y ve que la moneda muestra águila; ¿cuál es la probabilidad de que la cara inferior sea águila?

   Vuelve a cerrar los ojos y lanza nuevamente la misma moneda. ¿Cuál es la probabilidad de que la cara inferior sea águila?

   Abre los ojos y ve que la moneda muestra águila; ¿cuál es la probabilidad de que la cara inferior sea águila?

   Desecha esta moneda, elige otra al azar y la lanza. ¿Cuál es la probabilidad de que muestre águila?


---
11.

Sean $A$ y $B$ eventos independientes; muestra que $A^{c}$ y $B$ son independientes, y deduce que $A^{c}$ y $B^{c}$ son independientes.

---
12.

Se lanza un dado $n$ veces. Sea $A_{ij}$ el evento de que la $i$-ésima y la $j$-ésima tiradas producen el mismo número.  
   Muestra que los eventos $\{A_{ij} : 1 \le i < j \le n\}$ son independientes por pares pero no independientes (en conjunto).

---
13.

Se lanza repetidamente una moneda justa. Muestra que las dos afirmaciones siguientes son equivalentes:
   (a) Los resultados de tiradas diferentes son independientes.  
   (b) Para cualquier secuencia finita dada de caras y sellos, la probabilidad de que esta secuencia ocurra en las primeras $m$ tiradas es $2^{-m}$, donde $m$ es la longitud de la secuencia.

---
14.

Sea $\Omega = \{1, 2, \ldots, p\}$ donde $p$ es primo, $\mathcal{F}$ el conjunto de todos los subconjuntos de $\Omega$, y $\mathbb{P}(A) = |A|/p$ para todo $A \in \mathcal{F}$.  
   Muestra que, si $A$ y $B$ son eventos independientes, entonces al menos uno de $A$ y $B$ es $\varnothing$ o $\Omega$.

---
15.

Muestra que la independencia condicional de $A$ y $B$ dado $C$ ni implica, ni es implicada por, la independencia de $A$ y $B$.  
   ¿Para qué eventos $C$ sucede que, para todos $A$ y $B$, los eventos $A$ y $B$ son independientes si y sólo si son independientes condicionalmente dado $C$?

---
16.

Calcula la probabilidad de que una mano de 13 cartas repartida de una baraja normal barajada de 52 cartas contenga exactamente dos reyes y un as.  
   ¿Cuál es la probabilidad de que contenga exactamente un as dado que contiene exactamente dos reyes?

---
17.

Una caminata aleatoria simétrica tiene lugar en los enteros $0, 1, 2, \ldots, N$ con barreras absorbentes en $0$ y $N$, comenzando en $k$.  
   Muestra que la probabilidad de que la caminata nunca sea absorbida es cero.

---
18.

El llamado “principio de la cosa segura” afirma que si prefieres $x$ a $y$ dado $C$, y también prefieres $x$ a $y$ dado $C^c$, entonces seguramente prefieres $x$ a $y$.  
   ¿De acuerdo?

---
19.

Un mazo contiene $m$ cartas, etiquetadas $1, 2, \ldots, m$. Las cartas se reparten en un orden aleatorio, una por una.  
   Dado que la etiqueta de la $k$-ésima carta repartida es la mayor de las primeras $k$ cartas repartidas, ¿cuál es la probabilidad de que sea también la mayor del mazo?

---
20.

Muestra que la probabilidad de que ocurra exactamente uno de los eventos $A$ y $B$ es

$$
\mathbb{P}(A) + \mathbb{P}(B) - 2\mathbb{P}(A \cap B).
$$

---
21.

Prueba que

$$
\mathbb{P}(A \cup B \cup C)
= 1 - \mathbb{P}(A^{c} \mid B^{c} \cap C^{c})\,\mathbb{P}(B^{c} \mid C^{c})\,\mathbb{P}(C^{c}).
$$

---
22.

(a) Si $A$ es independiente de sí mismo, muestra que $\mathbb{P}(A)$ es $0$ o $1$.  

(b) Si $\mathbb{P}(A)$ es $0$ o $1$, muestra que $A$ es independiente de todo evento $B$.

---
23.

Sea $\mathcal{F}$ una $\sigma$-álgebra de subconjuntos de $\Omega$, y supón que  
$\mathbb{P} : \mathcal{F} \to [0,1]$ satisface:  
(i) $\mathbb{P}(\Omega) = 1$, y  
(ii) $\mathbb{P}$ es aditiva, en el sentido de que $\mathbb{P}(A \cup B) = \mathbb{P}(A) + \mathbb{P}(B)$ siempre que $A \cap B = \varnothing$.  
Muestra que $\mathbb{P}(\varnothing) = 0$.

---
24.

Supón que $(\Omega, \mathcal{F}, \mathbb{P})$ es un espacio de probabilidad y que $B \in \mathcal{F}$ satisface $\mathbb{P}(B) > 0$.  

Define $\mathbb{Q} : \mathcal{F} \to [0,1]$ por

$$
\mathbb{Q}(A) = \mathbb{P}(A \mid B).
$$

Muestra que $(\Omega, \mathcal{F}, \mathbb{Q})$ es un espacio de probabilidad.  
Si $C \in \mathcal{F}$ y $\mathbb{Q}(C) > 0$, muestra que

$$
\mathbb{Q}(A \mid C) = \mathbb{P}(A \mid B \cap C);
$$

---
25.

Sean $B_1, B_2, \ldots$ una partición del espacio muestral $\Omega$, cada $B_j$ con probabilidad positiva, y muestra que

$$
\mathbb{P}(A) = \sum_{j=1}^{\infty} \mathbb{P}(A \mid B_j)\,\mathbb{P}(B_j).
$$

---
26.

Prueba la fórmula de Bayes: si $A_1, A_2, \ldots, A_n$ es una partición de $\Omega$, cada $A_i$ con probabilidad positiva, entonces

$$
\mathbb{P}(A_j \mid B)
= \frac{\mathbb{P}(B \mid A_j)\mathbb{P}(A_j)}
{\sum_{i=1}^{n} \mathbb{P}(B \mid A_i)\mathbb{P}(A_i)}.
$$


---
27.

Sea $X$ una variable aleatoria en un espacio de probabilidad dado, y sea $a \in \mathbb{R}$. Muestra que  
   (i) $aX$ es una variable aleatoria,  
   (ii) $X - X = 0$, la variable aleatoria que toma siempre el valor $0$, y que $X + X = 2X$.

---
28.

Una variable aleatoria $X$ tiene función de distribución $F$. ¿Cuál es la función de distribución de
   
   $$
   Y = aX + b,
   $$
   
   donde $a$ y $b$ son constantes reales?

---
29.

Se lanza una moneda justa $n$ veces. Muestra que, bajo suposiciones razonables, la probabilidad de obtener exactamente $k$ caras es
   
   $$
   \binom{n}{k}\left(\tfrac{1}{2}\right)^n.
   $$
   
   ¿Cuál es la cantidad correspondiente cuando la cara aparece con probabilidad $p$ en cada lanzamiento?

---
30.

Muestra que si $F$ y $G$ son funciones de distribución y $0 \le \lambda \le 1$, entonces
   
   $$
   \lambda F + (1 - \lambda)G
   $$
   
   es una función de distribución.  
   ¿Es el producto $FG$ una función de distribución?

---
31.

Sea $F$ una función de distribución y $r$ un entero positivo. Muestra que las siguientes son funciones de distribución:
   (a) $F(x)^r$,  
   (b) $1 - \{1 - F(x)\}^r$,  
   (c) $F(x) + \{1 - F(x)\}\log\{1 - F(x)\}$,  
   (d) $\{F(x) - 1\}e + \exp\{1 - F(x)\}$.


---
32.

Sea $X$ una variable aleatoria con función de distribución $F$, y sea  
   $a = (a_m : -\infty < m < \infty)$ una sucesión estrictamente creciente de números reales que satisface
   $a_{-m} \to -\infty$ y $a_m \to \infty$ cuando $m \to \infty$.  
   Define

   $$
   G(x) = \mathbb{P}(X \le a_m) \quad \text{cuando } a_{m-1} \le x < a_m,
   $$
   
   de modo que $G$ es la función de distribución de una variable aleatoria discreta.  
   ¿Cómo se comporta la función $G$ cuando la sucesión $a$ se elige de tal manera que
   
   $$
   \sup_m |a_m - a_{m-1}|
   $$
   
   se hace cada vez más pequeña?

---
33.

Sea $X$ una variable aleatoria y sea $g : \mathbb{R} \to \mathbb{R}$ continua y estrictamente creciente.  
   Muestra que $Y = g(X)$ es una variable aleatoria.

---
34.

Sea $X$ una variable aleatoria con función de distribución

   $$
   \mathbb{P}(X \le x) =
   \begin{cases}
   0, & \text{si } x \le 0,\\[4pt]
   x, & \text{si } 0 < x \le 1,\\[4pt]
   1, & \text{si } x > 1.
   \end{cases}
   $$

   Sea $F$ una función de distribución que es continua y estrictamente creciente.  
   Muestra que $Y = F^{-1}(X)$ es una variable aleatoria cuya función de distribución es $F$.  
   ¿Es necesario que $F$ sea continua y/o estrictamente creciente?

---
35.

Sea $X$ una variable aleatoria con función de distribución continua $F$.  
   Halla expresiones para las funciones de distribución de las siguientes variables aleatorias:

   (a) $X^2$,  
   (b) $\sqrt{X}$,  
   (c) $\sin X$,  
   (d) $G^{-1}(X)$,  
   (e) $F(X)$,  
   (f) $G^{-1}(F(X))$,

   donde $G$ es una función continua y estrictamente creciente.

---
36.

Sea $X$ una variable aleatoria con función de distribución $F$, y sean $a < b$.  
   Esboza las funciones de distribución de las variables aleatorias “truncadas” $Y$ y $Z$ dadas por

   $$
   Y =
   \begin{cases}
   a, & \text{si } X < a,\\
   X, & \text{si } a \le X \le b,\\
   b, & \text{si } X > b,
   \end{cases}
   \qquad
   Z =
   \begin{cases}
   X, & \text{si } |X| \le b,\\
   0, & \text{si } |X| > b.
   \end{cases}
   $$

   Indica cómo se comportan estas funciones de distribución cuando $a \to -\infty$, $b \to \infty$.

---
37.

Se lanza dos veces una moneda justa. Sea $X$ el número de caras, y sea $W$ la función indicadora del evento $\{X = 2\}$.  
   Encuentra $\mathbb{P}(X = x, W = w)$ para todos los valores apropiados de $x$ y $w$.

---
38.

Sea $X$ una variable aleatoria de Bernoulli, de modo que $\mathbb{P}(X = 0) = 1 - p$, $\mathbb{P}(X = 1) = p$.  
   Sea $Y = 1 - X$ y $Z = XY$.  
   Encuentra $\mathbb{P}(X = x, Y = y)$ y $\mathbb{P}(X = x, Z = z)$ para $x, y, z \in \{0,1\}$.

---
39.

Las variables aleatorias $X$ e $Y$ tienen función de distribución conjunta

   $$
   F_{X,Y}(x,y) =
   \begin{cases}
   0, & \text{si } x < 0,\\[4pt]
   (1 - e^{-x})\left(\dfrac{1}{2} + \dfrac{1}{\pi}\tan^{-1} y\right), & \text{si } x \ge 0.
   \end{cases}
   $$

   Muestra que $X$ e $Y$ están distribuidas (conjuntamente) de manera continua.

---
40.

Sean $X$ e $Y$ variables aleatorias con función de distribución conjunta $F$. Muestra que

   $$
   \mathbb{P}(a < X \le b,\; c < Y \le d)
   = F(b,d) - F(a,d) - F(b,c) + F(a,c)
   $$

   siempre que $a < b$ y $c < d$.


---
41.

Los autobuses llegan a intervalos de diez minutos empezando al mediodía.  
   Un hombre llega a la parada un número aleatorio $X$ de minutos después del mediodía, donde $X$ tiene función de distribución

   $$
   \mathbb{P}(X \le x) =
   \begin{cases}
   0, & \text{si } x < 0,\\[4pt]
   x/60, & \text{si } 0 \le x \le 60,\\[4pt]
   1, & \text{si } x > 60.
   \end{cases}
   $$

   ¿Cuál es la probabilidad de que espere menos de cinco minutos por un autobús?

---
42.

Las aerolíneas encuentran que cada pasajero que reserva un asiento no se presenta con probabilidad $\tfrac{1}{10}$, independientemente de los demás pasajeros.  
   Así, Teeny Weeny Airlines siempre vende 10 boletos para su avión de 9 asientos, mientras que Blockbuster Airways siempre vende 20 boletos para su avión de 18 asientos.  
   ¿Cuál de las dos tiene sobreventa con más frecuencia?


---
43.

Sean $X_1, X_2, X_3$ variables aleatorias independientes que toman valores en los enteros positivos y que tienen funciones de masa dadas por  

$$
\mathbb{P}(X_i = x) = (1 - p_i)p_i^{x-1} \quad \text{para } x = 1, 2, \ldots,\; i = 1,2,3.
$$

(a) Muestra que

$$
\mathbb{P}(X_1 < X_2 < X_3)
= \frac{(1 - p_1)(1 - p_2)p_2 p_3^{2}}{(1 - p_2 p_3)(1 - p_1 p_2 p_3)}.
$$

(b) Encuentra $\mathbb{P}(X_1 \le X_2 \le X_3)$.

---
44.

Tres jugadores, $A$, $B$ y $C$, se turnan para lanzar un dado; lo hacen en el orden

$$
A B C A B C A \ldots
$$

(a) Muestra que la probabilidad de que, de los tres jugadores, $A$ sea el primero en sacar un $6$, $B$ el segundo y $C$ el tercero, es $216/1001$.

(b) Muestra que la probabilidad de que el primer $6$ que aparezca sea lanzado por $A$, el segundo $6$ sea lanzado por $B$ y el tercer $6$ por $C$, es $46656/753571$.

---
45.

Sean $X_r$, $1 \le r \le n$, variables aleatorias independientes que son simétricas respecto de $0$; es decir, $X_r$ y $-X_r$ tienen la misma distribución. Muestra que, para todo $x$,

$$
\mathbb{P}(S_n \ge x) = \mathbb{P}(S_n \le -x),
$$

donde

$$
S_n = \sum_{r=1}^{n} X_r.
$$

¿Es necesariamente verdadera esta conclusión sin la suposición de independencia?

---
46.

Muestra lo siguiente:

(a)  

$$
\mathbb{E}(aY + bZ \mid X) = a\,\mathbb{E}(Y \mid X) + b\,\mathbb{E}(Z \mid X)
\quad \text{para } a,b \in \mathbb{R},
$$

(b)  

$$
\mathbb{E}(Y \mid X) \ge 0 \quad \text{si } Y \ge 0,
$$

(c)  

$$
\mathbb{E}(1 \mid X) = 1,
$$

(d)  
Si $X$ y $Y$ son independientes, entonces  

$$
\mathbb{E}(Y \mid X) = \mathbb{E}(Y),
$$

(e)  

$$
\mathbb{E}(Y\,g(X) \mid X) = g(X)\,\mathbb{E}(Y \mid X)
\quad \text{para cualquier función adecuada } g,
$$

(f) (propiedad de la torre)  

$$
\mathbb{E}\big[\mathbb{E}(Y \mid X, Z)\mid X\big]
= \mathbb{E}(Y \mid X)
= \mathbb{E}\big[\mathbb{E}(Y \mid X)\mid X,Z\big].
$$

---
47.

Unicidad de la esperanza condicional.  
Supón que $X$ y $Y$ son variables aleatorias discretas, y que $\varphi(X)$ y $\psi(X)$ son dos funciones de $X$ que satisfacen

$$
\mathbb{E}\big(\varphi(X)\,g(X)\big)
= \mathbb{E}\big(\psi(X)\,g(X)\big)
= \mathbb{E}\big(Y\,g(X)\big)
$$

para toda función $g$ para la cual existan las esperanzas correspondientes.  
Muestra que $\varphi(X)$ y $\psi(X)$ son casi seguramente iguales, es decir,

$$
\mathbb{P}\big(\varphi(X) = \psi(X)\big) = 1.
$$

---
48.

Considera una caminata aleatoria simple en el conjunto $\{0,1,2,\ldots,N\}$ en la que cada paso es hacia la derecha con probabilidad $p$ o hacia la izquierda con probabilidad $q = 1 - p$. Se colocan barreras absorbentes en $0$ y en $N$.  

Muestra que el número $X$ de pasos positivos de la caminata antes de la absorción satisface

$$
\mathbb{E}(X) = \tfrac{1}{2}\bigl\{D_k - k + N(1 - p_k)\bigr\},
$$

donde $D_k$ es el número medio de pasos hasta la absorción y $p_k$ es la probabilidad de absorción en $0$.

---
49.

Muestra que si $\operatorname{var}(X) = 0$ entonces $X$ es casi seguramente constante; es decir, existe $a \in \mathbb{R}$ tal que  

$$
\mathbb{P}(X = a) = 1.
$$

(Primero muestra que si $\mathbb{E}(X^{2}) = 0$ entonces  

$$
\mathbb{P}(X = 0) = 1.)
$$

---
50.
  
(a) Sea $X$ una variable aleatoria discreta y sea $g : \mathbb{R} \to \mathbb{R}$. Muestra que, cuando la suma es absolutamente convergente,

$$
\mathbb{E}(g(X)) = \sum_{x} g(x)\,\mathbb{P}(X = x).
$$

(b) Si $X$ e $Y$ son independientes y $g,h : \mathbb{R} \to \mathbb{R}$, muestra que

$$
\mathbb{E}(g(X)h(Y)) = \mathbb{E}(g(X))\,\mathbb{E}(h(Y))
$$

siempre que estas esperanzas existan.


---
51.

Si $X$ es geométrica, muestra que

$$
\mathbb{P}(X = n + k \mid X > n) = \mathbb{P}(X = k)
$$

para $k, n \ge 1$.  
¿Por qué crees que a esto se le llama la propiedad de “falta de memoria”?  
¿Alguna otra distribución sobre los enteros positivos tiene esta propiedad?

---
52.

Muestra que la suma de dos variables binomiales independientes, $\operatorname{bin}(m,p)$ y $\operatorname{bin}(n,p)$ respectivamente, es $\operatorname{bin}(m+n,p)$.


---
53.
  
(a) Si $X$ toma valores enteros no negativos, muestra que

$$
\mathbb{E}(X) = \sum_{n=0}^{\infty} \mathbb{P}(X > n).
$$

(b) Una urna contiene $b$ bolas azules y $r$ bolas rojas. Las bolas se extraen al azar hasta que se extrae la primera bola azul. Muestra que el número esperado de bolas extraídas es

$$
\frac{b + r + 1}{b + 1}.
$$

(c) Se devuelven las bolas a la urna y luego se extraen al azar hasta que todas las bolas restantes sean del mismo color. Halla el número esperado de bolas que quedan en la urna.


---
54.

Sea $\mathbf{X} = (X_1, X_2, \ldots, X_n)$ un vector de variables aleatorias.  
La matriz de covarianzas $\mathbf{V}(\mathbf{X})$ de $\mathbf{X}$ se define como la matriz simétrica $n \times n$ con entradas $(v_{ij} : 1 \le i,j \le n)$ dadas por  

$$
v_{ij} = \operatorname{cov}(X_i, X_j).
$$

Muestra que

$$
\lvert \mathbf{V}(\mathbf{X}) \rvert = 0
$$

si y sólo si las $X_i$ son linealmente dependientes con probabilidad uno, en el sentido de que

$$
\mathbb{P}(a_1 X_1 + a_2 X_2 + \cdots + a_n X_n = b) = 1
$$

para algunos $a_1,\ldots,a_n$ y $b$.  
(Aquí $\lvert \mathbf{V} \rvert$ denota el determinante de $\mathbf{V}$.)

---
55.

Sean $X$ e $Y$ variables aleatorias de Bernoulli independientes con parámetro $\tfrac{1}{2}$.  
Muestra que $X + Y$ y $\lvert X - Y \rvert$ son dependientes aunque no estén correlacionadas.

---
56.

Recorrido de una caminata aleatoria. Sea $\{X_n : n \ge 1\}$ una sucesión de variables aleatorias independientes e idénticamente distribuidas que toman valores enteros. Sea $S_0 = 0$, $S_n = \sum_{i=1}^{n} X_i$. El recorrido $R_n$ de $S_0, S_1, \ldots, S_n$ es el número de valores distintos que toma la sucesión. Muestra que

$$
\mathbb{P}(R_n = R_{n-1} + 1) = \mathbb{P}(S_1, S_2, \ldots, S_n \ne 0),
$$

y deduce que, cuando $n \to \infty$,

$$
\frac{1}{n}\,\mathbb{E}(R_n) \to \mathbb{P}(S_k \ne 0 \text{ para todo } k \ge 1).
$$

De aquí muestra que, para la caminata aleatoria simple,

$$
n^{-1}\mathbb{E}(R_n) \to |p - q| \quad \text{cuando } n \to \infty.
$$

---
57.

¿Para qué valores de los parámetros son funciones de densidad de probabilidad las siguientes funciones?

   (a)  

   $$
   f(x) = C\{x(1-x)\}^{-1/2}, \quad 0 < x < 1,
   $$

   la función de densidad de la “ley del arcoseno”.

   (b)  

   $$
   f(x) = C\exp(-x - e^{-x}), \quad x \in \mathbb{R},
   $$

   la función de densidad de la “distribución de valores extremos”.

   (c)  

   $$
   f(x) = C(1 + x^{2})^{-m}, \quad x \in \mathbb{R}.
   $$

---
58.

Encuentra la función de densidad de $Y = aX$, donde $a > 0$, en términos de la función de densidad de $X$.  
   Muestra que las variables aleatorias continuas $X$ y $-X$ tienen la misma función de distribución si y sólo si

   $$
   f_X(x) = f_X(-x) \quad \text{para todo } x \in \mathbb{R}.
   $$

---
59.

Si $f$ y $g$ son funciones de densidad de variables aleatorias $X$ e $Y$, muestra que

$$
\alpha f + (1-\alpha)g
$$

es una función de densidad para $0 \le \alpha \le 1$, y describe una variable aleatoria cuya función de densidad sea ésta.

---
60.

¿Para qué valores de $\alpha$ es finita $\mathbb{E}(|X|^\alpha)$, si la función de densidad de $X$ es:

   (a)  

   $$
   f(x) = e^{-x} \quad \text{para } x \ge 0,
   $$

   (b)  

   $$
   f(x) = C(1 + x^2)^{-m} \quad \text{para } x \in \mathbb{R}\;?
   $$

   Si $\alpha$ no es entero, entonces $\mathbb{E}(|X|^\alpha)$ se llama el momento fraccionario de orden $\alpha$ de $X$, siempre que la esperanza esté bien definida.

---
61.

Sean $X_1, X_2, \ldots, X_n$ variables aleatorias independientes e idénticamente distribuidas para las cuales existe $\mathbb{E}(X_1^{-1})$.  
   Muestra que, si $m \le n$, entonces

   $$
   \mathbb{E}(S_m/S_n) = m/n,
   $$

   donde

   $$
   S_m = X_1 + X_2 + \cdots + X_m.
   $$


---
62.

Sea $X$ una variable aleatoria no negativa con función de densidad $f$. Muestra que

   $$
   \mathbb{E}(X^r) = \int_{0}^{\infty} r x^{r-1}\,\mathbb{P}(X > x)\,dx
   $$

   para cualquier $r \ge 1$ para el cual la esperanza sea finita.

---
63.

Muestra que la media $\mu$, la mediana $m$ y la varianza $\sigma^2$ de la variable aleatoria continua $X$ satisfacen

$$
(\mu - m)^2 \le \sigma^2.
$$

---
64.

Sea $X$ con distribución uniforme en $[0,1]$. ¿Para qué función $g$ se tiene que $Y = g(X)$ tenga distribución exponencial con parámetro $1$?

---
65.

Encuentra la función de distribución de una variable aleatoria $X$ con distribución de Cauchy.  
   ¿Para qué valores de $\alpha$ tiene $|X|$ un momento finito (posiblemente fraccionario) de orden $\alpha$?

---
66.

Distribución log-normal. Sea $Y = e^{X}$ donde $X$ tiene distribución $N(0,1)$.  
Encuentra la función de densidad de $Y$.

---
67.

Sea $X \sim N(\mu, \sigma^{2})$. Muestra que

$$
\mathbb{E}\big((X - \mu)g(X)\big) = \sigma^{2}\mathbb{E}\big(g'(X)\big)
$$

cuando ambos lados existan.

---
68.

Muestra que la esperanza condicional $\psi(X) = \mathbb{E}(Y \mid X)$ satisface

$$
\mathbb{E}(\psi(X)g(X)) = \mathbb{E}(Yg(X)),
$$

para cualquier función $g$ para la cual existan ambas esperanzas.

---
69.

Construye un ejemplo de dos variables aleatorias $X$ y $Y$ para las cuales $\mathbb{E}(Y) = \infty$ pero tales que

$$
\mathbb{E}(Y \mid X) < \infty
$$

casi seguramente.

---
70.

Encuentra la función de densidad condicional y la esperanza de $Y$ dado $X$ cuando tienen función de densidad conjunta:

   (a)

   $$
   f(x,y) = \lambda^{2}e^{-\lambda y}
   \quad \text{para } 0 \le x \le y < \infty,
   $$

   (b)

   $$
   f(x,y) = x e^{-x(y+1)}
   \quad \text{para } x,y \ge 0.
   $$

---
71.

Sea $Y$ distribuida como $\operatorname{bin}(n, X)$, donde $X$ es una variable aleatoria con distribución beta en $[0,1]$ con parámetros $a$ y $b$.  
   Describe la distribución de $Y$, y halla su media y varianza.  
   ¿Cuál es la distribución de $Y$ en el caso especial en que $X$ es uniforme?

---
72.

Sea $\{X_r : r \ge 1\}$ una sucesión de variables aleatorias independientes y uniformemente distribuidas en $[0,1]$. Sea $0 < x < 1$ y define

$$
N = \min\{n \ge 1 : X_1 + X_2 + \cdots + X_n > x\}.
$$

Muestra que

$$
\mathbb{P}(N > n) = \frac{x^n}{n!},
$$
y, por lo tanto, halla la media y la varianza de $N$.

---
73.

Sean $X$ e $Y$ variables aleatorias con correlación $\rho$. Muestra que

$$
\mathbb{E}(\operatorname{var}(Y \mid X)) \le (1 - \rho^2)\operatorname{var} Y.
$$

---
74.

Sean $X$, $Y$, $Z$ variables aleatorias independientes y exponenciales con parámetros respectivos $\lambda$, $\mu$, $\nu$.  
Encuentra

$$
\mathbb{P}(X < Y < Z).
$$

---
75.

Sean $X$ e $Y$ con densidad conjunta

$$
f(x,y) = c\,x(y-x)e^{-y}, \quad 0 \le x \le y < \infty.
$$

(a) Encuentra $c$.

(b) Muestra que:

$$
f_{X\mid Y}(x \mid y) = 6x(y-x)y^{-3}, \quad 0 \le x \le y,
$$

$$
f_{Y\mid X}(y \mid x) = (y-x)e^{x-y}, \quad 0 \le x \le y < \infty.
$$

---
76.

Sean $X$, $Y$ y $Z$ independientes y uniformemente distribuidas en $[0,1]$.  
Encuentra la función de densidad conjunta de $XY$ y $Z^2$, y muestra que

$$
\mathbb{P}(XY < Z^2) = \frac{5}{9}.
$$

---
77.

Sean $X$ e $Y$ variables aleatorias exponenciales independientes con parámetro $1$.  
Encuentra la función de densidad conjunta de

$$
U = X + Y \quad \text{y} \quad V = \frac{X}{X + Y},
$$

y deduce que $V$ está uniformemente distribuida en $[0,1]$.

---
78.

Sea $X$ uniformemente distribuida en $[0, \tfrac{1}{2}\pi]$.  
   Encuentra la función de densidad de

$$
Y = \sin X.
$$

---
79.

Encuentra la función de densidad de $Y = \sin^{-1} X$ cuando:

   (a) $X$ está uniformemente distribuida en $[0,1]$,

   (b) $X$ está uniformemente distribuida en $[-1,1]$.

---
80.

(a) Sean $X$, $Y$ y $Z$ independientes y uniformemente distribuidas en $[0,1]$. Encuentra la función de densidad de

$$
X + Y + Z.
$$

(b) Si $\{X_r : r \ge 1\}$ son independientes y uniformemente distribuidas en $[0,1]$, muestra que la densidad de

$$
\sum_{r=1}^{n} X_r
$$

en cualquier punto $x \in (0,n)$ es un polinomio en $x$ de grado $n-1$.

---
81.

Para variables aleatorias independientes e idénticamente distribuidas $X$ e $Y$, muestra que

$$
U = X + Y \quad \text{y} \quad V = X - Y
$$

no están correlacionadas pero no necesariamente son independientes.  
Muestra que $U$ y $V$ son independientes si $X$ e $Y$ son $N(0,1)$.

---
82.

Sean $X_1, X_2, \ldots, X_n$ variables independientes $N(0,1)$.

(a) Muestra que

$$
X_1^{2} \sim \chi^{2}(1).
$$

(b) Muestra que

$$
X_1^{2} + X_2^{2} \sim \chi^{2}(2)
$$

expresando su función de distribución como una integral y cambiando a coordenadas polares.

(c) Más generalmente, muestra que

$$
X_1^{2} + X_2^{2} + \cdots + X_n^{2} \sim \chi^{2}(n).
$$


---
83.

Sean $X$ e $Y$ con distribución normal bivariante con medias $\mu_1$, $\mu_2$, varianzas $\sigma_1^{2}$, $\sigma_2^{2}$ y correlación $\rho$. Muestra que

(a)

$$
\mathbb{E}(X \mid Y) = \mu_1 + \rho\sigma_1\,(Y - \mu_2)/\sigma_2,
$$

(b) la varianza de la densidad condicional $f_{X\mid Y}$ es

$$
\operatorname{var}(X \mid Y) = \sigma_1^{2}(1 - \rho^{2}).
$$

---
84.

Sean $X$ e $Y$ con densidad conjunta $f$. Encuentra la función de densidad de

$$
Y/X.
$$

---
85.

Encuentra la función de densidad marginal del estadístico de orden $k$-ésimo $X_{(k)}$ de una muestra de tamaño $n$:

(a) integrando el resultado del Problema (4.14.21),

(b) directamente.

---
86.

Encuentra la función de densidad conjunta de los estadísticos de orden de $n$ variables uniformes independientes en $[0,T]$.

---
87.

Sean $X_1, X_2, \ldots, X_n$ independientes y uniformemente distribuidas en $[0,1]$, con estadísticos de orden
$X_{(1)}, X_{(2)}, \ldots, X_{(n)}$.

(a) Muestra que, para $k$ fijo, la función de densidad de $nX_{(k)}$ converge cuando $n \to \infty$, y encuentra e identifica la función límite.

(b) Muestra que $\log X_{(k)}$ tiene la misma distribución que

$$
-\sum_{i=k}^{n} i^{-1}Y_i,
$$

donde las $Y_i$ son variables aleatorias independientes con distribución exponencial con parámetro $1$.

(c) Muestra que $Z_1, Z_2, \ldots, Z_n$, definidas por

$$
Z_k = \left(\frac{X_{(k)}}{X_{(k+1)}}\right)^{k} \quad \text{para } k < n,
\qquad
Z_n = \bigl(X_{(n)}\bigr)^{n},
$$

son variables aleatorias independientes con distribución uniforme en $[0,1]$.


---
88.

Para una caminata aleatoria simple $S$ con $S_0 = 0$ y $p = 1 - q < \tfrac{1}{2}$, muestra que el máximo

$$
M = \max\{S_n : n \ge 0\}
$$

satisface

$$
\mathbb{P}(M \ge r) = (p/q)^r \quad \text{para } r \ge 0.
$$

---
89.

Usa funciones generatrices para mostrar que, para una caminata aleatoria simétrica,

(a)

$$
2k\,f_0(2k) = \mathbb{P}(S_{2k-2} = 0) \quad \text{para } k \ge 1,
$$

(b)

$$
\mathbb{P}(S_1S_2\cdots S_{2n} \ne 0) = \mathbb{P}(S_{2n} = 0) \quad \text{para } n \ge 1.
$$


---
90.

Desigualdad de Jensen. Se dice que una función $u:\mathbb{R}\to\mathbb{R}$ es convexa si para todo real $a$ existe $\lambda$, que depende de $a$, tal que

$$
u(x) \ge u(a) + \lambda(x-a) \quad \text{para todo } x.
$$

Muestra que, si $u$ es convexa y $X$ es una variable aleatoria con media finita, entonces

$$
\mathbb{E}(u(X)) \ge u(\mathbb{E}(X)).
$$

---
91.

Sean $X_1, X_2, \ldots$ variables aleatorias que satisfacen

$$
\mathbb{E}\!\left(\sum_{i=1}^{\infty}|X_i|\right) < \infty.
$$

Muestra que

$$
\mathbb{E}\!\left(\sum_{i=1}^{\infty} X_i\right) = \sum_{i=1}^{\infty}\mathbb{E}(X_i).
$$


---
92.

Sea $\{X_n\}$ una sucesión de variables aleatorias que satisface $X_n \le Y$ c.s. para alguna $Y$ con $\mathbb{E}|Y| < \infty$.  
Muestra que

$$
\mathbb{E}\!\left(\limsup_{n\to\infty} X_n\right) \ge \limsup_{n\to\infty}\mathbb{E}(X_n).
$$

---
93.

Supón que $\mathbb{E}|X|^{r} < \infty$ donde $r>0$. Deduce que

$$
x^{r}\mathbb{P}(|X| \ge x) \to 0 \quad \text{cuando } x \to \infty.
$$

Recíprocamente, supón que

$$
x^{r}\mathbb{P}(|X| \ge x) \to 0 \quad \text{cuando } x \to \infty
$$

donde $r \ge 0$, y muestra que $\mathbb{E}|X|^{s} < \infty$ para $0 \le s < r$.

---
94.

Muestra que $\mathbb{E}|X| < \infty$ si y sólo si se cumple lo siguiente: para todo $\varepsilon > 0$, existe $\delta > 0$ tal que

$$
\mathbb{E}(|X|I_A) < \varepsilon
$$

para todo $A$ tal que $\mathbb{P}(A) < \delta$.


---
95.

Sean $X$ e $Y$ variables aleatorias independientes, cada una con distribución uniforme en $[0,1]$. Sea

$$
U = \min[X,Y] \quad \text{y} \quad V = \max[X,Y].
$$

Encuentra $\mathbb{E}(U)$, y a partir de ello calcula $\operatorname{cov}(U,V)$.


---
96.


Sean $X$ e $Y$ variables aleatorias continuas independientes. Muestra que

$$
\mathbb{E}(g(X)h(Y)) = \mathbb{E}(g(X))\,\mathbb{E}(h(Y)),
$$

siempre que existan estas esperanzas. Si $X$ e $Y$ tienen distribución exponencial con parámetro $1$, encuentra

$$
\mathbb{E}\!\left\{\exp\!\left(\tfrac{1}{2}(X+Y)\right)\right\}.
$$


---
97.

Se eligen tres puntos $A$, $B$, $C$ de manera independiente y al azar sobre la circunferencia de un círculo. Sea $b(x)$ la probabilidad de que al menos uno de los ángulos del triángulo $ABC$ exceda $x\pi$. Muestra que

$$
b(x)=
\begin{cases}
1-(3x-1)^2, & \text{si } \tfrac{1}{3}\le x\le \tfrac{1}{2},\\[6pt]
3(1-x)^2, & \text{si } \tfrac{1}{2}\le x\le 1.
\end{cases}
$$

A partir de esto, encuentra la densidad y la esperanza del ángulo mayor en el triángulo.


---
98.

Sea $\{X_r: 1 \le r \le n\}$ una familia de variables aleatorias independientes e idénticamente distribuidas con varianza finita, y define

$$
\bar{X} = n^{-1}\sum_{r=1}^{n} X_r.
$$

Muestra que

$$
\operatorname{cov}(\bar{X},\, X_r - \bar{X}) = 0.
$$

---
99.

Sean $X$ e $Y$ variables aleatorias independientes con varianzas finitas, y sean

$$
U = X + Y \quad \text{y} \quad V = XY.
$$

¿Bajo qué condición $U$ y $V$ no están correlacionadas?

---
100.

Sean $X$ e $Y$ variables aleatorias continuas independientes, y sea $U$ independiente de $X$ e $Y$ y que toma los valores $\pm 1$ con probabilidad $\tfrac{1}{2}$. Define

$$
S = UX \quad \text{y} \quad T = UY.
$$

Muestra que $S$ y $T$ son en general dependientes, pero $S^2$ y $T^2$ son independientes.


---
101.


Sean $X$ e $Y$ variables aleatorias exponenciales independientes con parámetros $\lambda$ y $\mu$. Muestra que

$$
Z = \min\{X,Y\}
$$

es independiente del evento $\{X < Y\}$. Encuentra:

(a)

$$
\mathbb{P}(X = Z),
$$

(b) las distribuciones de

$$
U = \max\{X - Y, 0\},
$$

denotada $(X - Y)^{+}$, y

$$
V = \max\{X,Y\} - \min\{X,Y\},
$$

(c)

$$
\mathbb{P}(X \le t < X + Y) \quad \text{donde } t > 0.
$$


---
102.

Se elige un punto $(X,Y)$ al azar, uniformemente, en el círculo unitario. Encuentra la densidad conjunta de $R$ y $X$, donde

$$
R^{2} = X^{2} + Y^{2}.
$$

---
103.

Se elige un punto $(X,Y,Z)$ uniformemente al azar dentro de la bola unitaria de $\mathbb{R}^{3}$. Encuentra la densidad conjunta de $Z$ y $R$, donde

$$
R^{2} = X^{2} + Y^{2} + Z^{2}.
$$

---
104.

Sean $X$ e $Y$ independientes y con distribución exponencial con parámetros $\lambda$ y $\mu$. Encuentra la distribución conjunta de

$$
S = X + Y
$$

y

$$
R = \frac{X}{X + Y}.
$$

¿Cuál es la densidad de $R$?

---
105.

Encuentra la densidad de

$$
Y = \frac{a}{1 + X^{2}},
$$

donde $X$ tiene distribución de Cauchy.

---
106.

Sea $X$ con distribución de Cauchy. Muestra que

$$
Y = X^{-1}
$$

también tiene distribución de Cauchy. Encuentra otra distribución no trivial con esta propiedad de invariancia.


---
107.

Sean $X$ e $Y$ independientes y con distribución gamma $\Gamma(\lambda,\alpha)$, $\Gamma(\lambda,\beta)$ respectivamente. Muestra que

$$
W = X + Y \quad \text{y} \quad Z = \frac{X}{X + Y}
$$

son independientes, y que $Z$ tiene distribución beta con parámetros $\alpha, \beta$.


---
108.

Sean $X_1$ y $X_2$ variables independientes con distribuciones $\chi^{2}(m)$ y $\chi^{2}(n)$, respectivamente.  
Muestra que

$$
X_1 + X_2
$$

tiene distribución $\chi^{2}(m+n)$.

---
109.

Muestra que la media de la distribución $t(r)$ es $0$, y que la media de la distribución $F(r,s)$ es

$$
\frac{s}{s-2}
$$

si $s > 2$. ¿Qué ocurre si $s \le 2$?

---
110.

Muestra que la distribución $t(1)$ y la distribución de Cauchy son la misma.


---
111.

Sean $X$ e $Y$ variables independientes con distribución exponencial con parámetro $1$. Muestra que

$$
X/Y
$$

tiene una distribución $F$. ¿Cuál?

---
112.

Elige dos puntos $A$ y $B$ de manera independiente y al azar sobre la circunferencia de un círculo $C$ con centro $O$ y radio unitario. Sea $\Pi$ la longitud de la perpendicular desde $O$ a la recta $AB$, y sea $\Theta$ el ángulo que $AB$ forma con la horizontal. Muestra que $(\Pi,\Theta)$ tiene densidad conjunta

$$
f(p,\theta)=\frac{1}{\pi^{2}\sqrt{1-p^{2}}}, \quad 0 \le p \le 1,\; 0 \le \theta < 2\pi.
$$


---
113.

Muestra que

$$
\int_{-\infty}^{\infty} e^{-x^{2}}\,dx = \sqrt{\pi},
$$

y deduce que

$$
f(x) = \frac{1}{\sigma\sqrt{2\pi}}\exp\left\{-\frac{(x-\mu)^{2}}{2\sigma^{2}}\right\},
\quad -\infty < x < \infty,
$$

es una función de densidad si $\sigma > 0$.

---
114.

Sean $X$ e $Y$ variables independientes con una misma función de densidad $f$. Muestra que

$$
\tan^{-1}(Y/X)
$$

tiene distribución uniforme en $\left(-\tfrac{1}{2}\pi, \tfrac{1}{2}\pi\right)$ si y sólo si

$$
\int_{-\infty}^{\infty} f(x)\,f(xy)\,|x|\,dx = \frac{1}{\pi(1+y^{2})}, \quad y \in \mathbb{R}.
$$

Verifica que esto es válido si $f$ es la función de densidad $N(0,1)$ o si

$$
f(x) = a(1 + x^{4})^{-1}
$$

para alguna constante $a$.

---
115.

Sean $X$ e $Y$ variables independientes $N(0,1)$, y piensa en $(X,Y)$ como un punto aleatorio en el plano. Cambia a coordenadas polares $(R,\Theta)$ dadas por

$$
R^{2} = X^{2} + Y^{2}, \quad \tan \Theta = Y/X;
$$

muestra que $R^{2}$ es $\chi^{2}(2)$, que $\tan \Theta$ tiene distribución de Cauchy, y que $R$ y $\Theta$ son independientes. Encuentra la densidad de $R$.

Encuentra

$$
\mathbb{E}(X^{2}/R^{2})
$$

y

$$
\mathbb{E}\left\{\frac{\min\{|X|,|Y|\}}{\max\{|X|,|Y|\}}\right\}.
$$

---
116.

Si $X$ e $Y$ son variables aleatorias independientes, muestra que

$$
U = \min\{X,Y\} \quad \text{y} \quad V = \max\{X,Y\}
$$

tienen funciones de distribución

$$
F_U(u) = 1 - \{1 - F_X(u)\}\{1 - F_Y(u)\}, 
\qquad
F_V(v) = F_X(v)F_Y(v).
$$

Sean ahora $X$ e $Y$ variables exponenciales independientes, de parámetro $1$. Muestra que

(a) $U$ es exponencial, de parámetro $2$,

(b) $V$ tiene la misma distribución que $X + \tfrac{1}{2}Y$. A partir de esto, encuentra la media y la varianza de $V$.

---
117.

Sean $X$ e $Y$ variables independientes con distribución exponencial con parámetros $\lambda$ y $\mu$, respectivamente. Sea

$$
U = \min\{X,Y\}, \quad V = \max\{X,Y\}, \quad W = V - U.
$$

(a) Encuentra

$$
\mathbb{P}(U = X) = \mathbb{P}(X \le Y).
$$

(b) Muestra que $U$ y $W$ son independientes.


---
118.

Sean $X$ e $Y$ variables aleatorias independientes no negativas con funciones de densidad continuas en $(0,\infty)$.

Si, dado $X + Y = u$, $X$ está uniformemente distribuida en $[0,u]$ cualquiera que sea el valor de $u$, muestra que $X$ e $Y$ tienen distribución exponencial.


---
119.

Sean $X_{(1)}, X_{(2)}, \ldots, X_{(n)}$ los estadísticos de orden de $n$ variables aleatorias independientes, uniformes en $[0,1]$. Muestra que:

(a)

$$
\mathbb{E}(X_{(r)}) = \frac{r}{n+1},
$$

(b)

$$
\operatorname{cov}(X_{(r)}, X_{(s)}) = \frac{r(n-s+1)}{(n+1)^2(n+2)} \quad \text{para } r \le s.
$$

---
120.

 
(a) Sean $X$, $Y$, $Z$ variables independientes $N(0,1)$, y sea

$$
R = \sqrt{X^{2}+Y^{2}+Z^{2}}.
$$

Muestra que

$$
X^{2}/R^{2}
$$

tiene distribución beta con parámetros $\tfrac{1}{2}$ y $1$, y es independiente de $R^{2}$.

(b) Sean $X$, $Y$, $Z$ independientes y uniformes en $[-1,1]$ y sea

$$
R = \sqrt{X^{2}+Y^{2}+Z^{2}}.
$$

Encuentra la densidad de $X^{2}/R^{2}$ dado que

$$
R^{2} \le 1.
$$


---
121.

Sean $\phi$ y $\Phi$ la función de densidad y la función de distribución normales estándar. Muestra que:

(a)

$$
\Phi(x) = 1 - \Phi(-x),
$$

(b)

$$
f(x) = 2\phi(x)\Phi(\lambda x), \quad -\infty < x < \infty,
$$

es la función de densidad de alguna variable aleatoria (denotada por $Y$), y que $|Y|$ tiene función de densidad $2\phi$.

(c) Sea $X$ una variable aleatoria normal estándar independiente de $Y$, y define

$$
Z = \frac{X + \lambda|Y|}{\sqrt{1+\lambda^{2}}}.
$$

Escribe la densidad conjunta de $Z$ y $|Y|$, y deduce que $Z$ tiene función de densidad $f$.


---
122.

Sean $X$, $Y$ y $\{U_r : r \ge 1\}$ variables aleatorias independientes, donde:

$$
\mathbb{P}(X = x) = (e-1)e^{-x}, 
\qquad
\mathbb{P}(Y = y) = \frac{1}{(e-1)y!}
\quad \text{para } x,y = 1,2,\ldots,
$$

y las $U_r$ son uniformes en $[0,1]$. Sea

$$
M = \max\{U_1, U_2, \ldots, U_Y\},
$$

y muestra que

$$
Z = X - M
$$

tiene distribución exponencial.


---
123.


Encuentra las funciones generatrices de las siguientes funciones de masa, e indica dónde convergen. A partir de ello, calcula sus medias y varianzas.

   (a)

   $$
   f(m) = \binom{n+m-1}{m} p^{n}(1-p)^{m}, \quad \text{para } m \ge 0.
   $$

   (b)

   $$
   f(m) = \{m(m+1)\}^{-1}, \quad \text{para } m \ge 1.
   $$

   (c)

   $$
   f(m) = \frac{(1-p)p^{|m|}}{1+p}, \quad \text{para } m = \ldots,-1,0,1,\ldots
   $$

   La constante $p$ satisface $0 < p < 1$.

---
124.

Sea $X \ (\ge 0)$ con función generatriz de probabilidades $G$ y escribe $t(n) = \mathbb{P}(X > n)$ para las probabilidades de “cola” de $X$. Muestra que la función generatriz de la sucesión $\{t(n): n \ge 0\}$ es

$$
T(s) = \frac{1 - G(s)}{1 - s}.
$$

Muestra que

$$
\mathbb{E}(X) = T(1)
$$

y

$$
\operatorname{var}(X) = 2T'(1) + T(1) - T(1)^{2}.
$$


---
125.

Sea $G_{X,Y}(s,t)$ la función generatriz de probabilidades conjunta de $X$ e $Y$. Muestra que

$$
G_X(s) = G_{X,Y}(s,1)
\quad \text{y} \quad
G_Y(t) = G_{X,Y}(1,t).
$$

Muestra que

$$
\mathbb{E}(XY)
= \left.\frac{\partial^{2}}{\partial s\,\partial t}\,G_{X,Y}(s,t)\right|_{s=t=1}.
$$


---
126.

Encuentra las funciones generatrices conjuntas de las siguientes funciones de masa conjuntas, e indica para qué valores de las variables las series convergen.

(a)

$$
f(j,k) = (1-\alpha)(\beta-\alpha)\alpha^{j}\beta^{-k-j-1},
\quad \text{para } 0 \le k \le j,
\quad \text{donde } 0<\alpha<1,\; \alpha<\beta.
$$

(b)

$$
f(j,k) = (e-1)e^{-(2k+1)}\frac{k^{j}}{j!},
\quad \text{para } j,k \ge 0.
$$

(c)

$$
f(j,k) = \binom{k}{j}\frac{p^{j+k}(1-p)^{k-j}}{k\log\{1/(1-p)\}},
\quad \text{para } 0 \le j \le k,\; k \ge 1,
\quad \text{donde } 0<p<1.
$$

Deduce las funciones generatrices marginales de probabilidades y las covarianzas.


---
127.

Se lanza una moneda $n$ veces, y en cada lanzamiento sale cara con probabilidad $p$. Suponiendo la independencia usual, muestra que la función generatriz conjunta de probabilidades de los números $H$ y $T$ de caras y cruces es

$$
G_{H,T}(x,y) = \{px + (1-p)y\}^{n}.
$$

Generaliza esta conclusión para encontrar la función generatriz conjunta de probabilidades de la distribución multinomial del Ejercicio (3.5.1).

---
128.

Sea $X$ con distribución binomial $\operatorname{bin}(n,U)$, donde $U$ es uniforme en $(0,1)$. Muestra que $X$ está uniformemente distribuida en $\{0,1,2,\ldots,n\}$.


---
129.

(a) Sea $X$ con distribución de Poisson con parámetro $Y$, donde $Y$ tiene distribución de Poisson con parámetro $\mu$. Muestra que

$$
G_X(x) = \exp\{\mu(xe^{x-1}-1)\}.
$$

(b) Sean $X_1, X_2, \ldots$ variables aleatorias independientes e idénticamente distribuidas con la función de masa logarítmica

$$
f(k) = \frac{(1-p)^k}{k\log(1/p)}, \quad k \ge 1,
$$

donde $0 < p < 1$. Si $N$ es independiente de las $X_i$ y tiene distribución de Poisson con parámetro $\mu$, muestra que

$$
Y = \sum_{i=1}^{N} X_i
$$

tiene una distribución binomial negativa.


---
130.

Sea $X$ con distribución binomial con parámetros $n$ y $p$, y muestra que

$$
\mathbb{E}\!\left(\frac{1}{1+X}\right)
= \frac{1-(1-p)^{n+1}}{(n+1)p}.
$$

Encuentra el límite de esta expresión cuando $n \to \infty$ y $p \to 0$, tomando el límite de tal manera que

$$
np \to \lambda \quad \text{donde } 0 < \lambda < \infty.
$$

Comenta.

---
131.

Se lanza repetidamente una moneda, y en cada lanzamiento sale cara con probabilidad $p$. Sea $h_n$ la probabilidad de obtener un número par de caras en las primeras $n$ tiradas, con la convención de que $0$ es un número par. Encuentra una ecuación en diferencias para $h_n$ y deduce que tienen función generatriz

$$
\frac{1}{2}\left\{(1+2ps-s)^{-1} + (1-s)^{-1}\right\}.
$$


---
132.

Si $\phi$ es una función característica, muestra que $\overline{\phi}$, $\phi^{2}$, $|\phi|^{2}$ y $\operatorname{Re}(\phi)$ son funciones características. Muestra que $|\phi|$ no es necesariamente una función característica.


---
133.

Muestra que

$$
\mathbb{P}(X \ge x) \le \inf_{t\ge 0}\{e^{-tx}M_X(t)\},
$$

donde $M_X$ es la función generatriz de momentos de $X$.

---
134.

Sea $X$ con distribución $\Gamma(\lambda,m)$ y sea $Y$ independiente de $X$ con distribución beta con parámetros $n$ y $m-n$, donde $m$ y $n$ son enteros no negativos que satisfacen $n \le m$. Muestra que

$$
Z = XY
$$

tiene distribución $\Gamma(\lambda,n)$.

---
135.

Encuentra la función característica de $X^{2}$ cuando $X$ tiene distribución $N(\mu,\sigma^{2})$.

---
136.

Sean $X_1, X_2, \ldots$ variables independientes $N(0,1)$. Usa funciones características para hallar la distribución de:

(a) 

$$
X_1^{2},
$$

(b)

$$
\sum_{i=1}^{n} X_i^{2},
$$

(c)

$$
X_1/X_2,
$$

(d)

$$
X_1X_2,
$$

(e)

$$
X_1X_2 + X_3X_4.
$$


---
137.

Sean $X$ e $Y$ variables independientes $N(0,1)$, y sean $U$ y $V$ independientes de $X$ e $Y$. Muestra que

$$
Z = \frac{UX + VY}{\sqrt{U^{2}+V^{2}}}
$$

tiene distribución $N(0,1)$. Formula una extensión de este resultado que cubra el caso en que $X$ e $Y$ tienen una distribución normal bivariante con medias cero, varianzas unitarias y correlación $\rho$.

---
138.

Sea $X$ exponencial con parámetro $\lambda$. Muestra mediante integración elemental que

$$
\mathbb{E}(e^{itX}) = \frac{\lambda}{\lambda - it}.
$$

---
139.

Encuentra las funciones características de las siguientes funciones de densidad:

(a)

$$
f(x) = \frac{1}{2}e^{-|x|} \quad \text{para } x \in \mathbb{R},
$$

(b)

$$
f(x) = \frac{1}{2}|x|e^{-|x|} \quad \text{para } x \in \mathbb{R}.
$$

---
140.

Sea $X_n$ una variable aleatoria discreta que toma valores en $\{1,2,\ldots,n\}$, y cada valor posible tiene probabilidad $n^{-1}$. Muestra que, cuando $n \to \infty$,

$$
\mathbb{P}(n^{-1}X_n \le y) \to y, \quad 0 \le y \le 1.
$$

---
141.

Sea $X_n$ con función de distribución

$$
F_n(x) = x - \frac{\sin(2n\pi x)}{2n\pi}, \quad 0 \le x \le 1.
$$

(a) Muestra que $F_n$ es en efecto una función de distribución, y que $X_n$ tiene una función de densidad.

(b) Muestra que, cuando $n \to \infty$, $F_n$ converge a la función de distribución uniforme, pero que la función de densidad de $F_n$ no converge a la función de densidad uniforme.


---
142.

Se lanza repetidamente una moneda, y en cada lanzamiento sale cara con probabilidad $p$. Sea $N$ el número mínimo de lanzamientos requeridos para obtener $k$ caras. Muestra que, cuando $p \downarrow 0$, la función de distribución de $2Np$ converge a la de una distribución gamma.


---
143.

Si $X$ es una variable aleatoria con valores enteros y función característica $\phi$, muestra que

$$
\mathbb{P}(X = k) = \frac{1}{2\pi}\int_{-\pi}^{\pi} e^{-itk}\phi(t)\,dt.
$$

¿Cuál es el resultado correspondiente para una variable aleatoria cuya distribución es aritmética con paso $\lambda$ (es decir, hay probabilidad uno de que $X$ sea un múltiplo de $\lambda$, y $\lambda$ es el mayor número positivo con esta propiedad)?


---
144.

Demuestra que, para $x \ge 0$, cuando $n \to \infty$,

(a)

$$
\sum_{\substack{k:\\ |k-\tfrac{1}{2}n|\le \tfrac{1}{2}x\sqrt{n}}}
\binom{n}{k}
\sim
2^{n}\int_{-x}^{x}\frac{1}{\sqrt{2\pi}}e^{-\tfrac{1}{2}u^{2}}\,du,
$$

(b)

$$
\sum_{\substack{k:\\ |k-n|\le x\sqrt{n}}}
\frac{n^{k}}{k!}
\sim
e^{n}\int_{-x}^{x}\frac{1}{\sqrt{2\pi}}e^{-\tfrac{1}{2}u^{2}}\,du.
$$

---
145.

Sea $X$ con distribución $\Gamma(1,s)$; dado que $X=x$, sea $Y$ con distribución de Poisson con parámetro $x$. Encuentra la función característica de $Y$, y muestra que

$$
\frac{Y-\mathbb{E}(Y)}{\sqrt{\operatorname{var}(Y)}} \xrightarrow{D} N(0,1)
\quad \text{cuando } s \to \infty.
$$

Explica la conexión con el teorema central del límite.

---
146.

Sean $X_1, X_2, \ldots$ variables aleatorias independientes que toman valores en los enteros positivos, cuya distribución común es no aritmética, en el sentido de que

$$
\gcd\{n:\mathbb{P}(X_1=n)>0\}=1.
$$

Demuestra que, para todo entero $x$, existen enteros no negativos $r=r(x)$, $s=s(x)$ tales que

$$
\mathbb{P}(X_1+\cdots+X_r - X_{r+1}-\cdots - X_{r+s} = x) > 0.
$$

---
147.

Demuestra el teorema central del límite local para sumas de variables aleatorias que toman valores enteros. Puedes suponer, para simplificar, que los sumandos tienen paso $1$, en el sentido de que

$$
\gcd\{|x|:\mathbb{P}(X=x)>0\}=1.
$$


---
148.

Una caminata aleatoria simétrica en dos dimensiones se define como una sucesión de puntos $\{(X_n,Y_n): n \ge 0\}$ que evoluciona de la siguiente manera: si $(X_n,Y_n)=(x,y)$ entonces $(X_{n+1},Y_{n+1})$ es uno de los cuatro puntos $(x\pm 1,y)$, $(x,y\pm 1)$, cada uno elegido con probabilidad igual $\tfrac{1}{4}$. Si $(X_0,Y_0)=(0,0)$:

(a) muestra que

$$
\mathbb{E}(X_n^{2}+Y_n^{2})=n,
$$

(b) encuentra la probabilidad $p_0(2n)$ de que la partícula esté en el origen después del paso $(2n)$-ésimo, y deduce que la probabilidad de regresar alguna vez al origen es $1$.

---
149.

Considera la caminata aleatoria unidimensional $\{S_n\}$ dada por

$$
S_{n+1}=
\begin{cases}
S_n+2, & \text{con probabilidad } p,\\
S_n-1, & \text{con probabilidad } q=1-p,
\end{cases}
$$

donde $0<p<1$. ¿Cuál es la probabilidad de alcanzar alguna vez el origen empezando desde $S_0=a$ donde $a>0$?


---
150.

Sean $X$ e $Y$ variables independientes que toman valores en los enteros positivos tales que

$$
\mathbb{P}(X=k \mid X+Y=n)=\binom{n}{k}p^{k}(1-p)^{\,n-k}
$$

para algún $p$ y para todo $0 \le k \le n$. Muestra que $X$ e $Y$ tienen distribuciones de Poisson.

---
151.

En un proceso de ramificación cuyos tamaños de familia tienen media $\mu$ y varianza $\sigma^{2}$, encuentra la varianza de $Z_n$, el tamaño de la $n$-ésima generación, dado que $Z_0=1$.


---
152.

Sea $X$ con función de densidad $f$ y función característica $\phi$, y supón que

$$
\int_{-\infty}^{\infty}|\phi(t)|\,dt < \infty.
$$

Deduce que

$$
f(x)=\frac{1}{2\pi}\int_{-\infty}^{\infty} e^{-itx}\phi(t)\,dt.
$$

---
153.

Se dice que una variable aleatoria $X$ es simétrica si $X$ y $-X$ están idénticamente distribuidas. Muestra que $X$ es simétrica si y sólo si la parte imaginaria de su función característica es idénticamente cero.


---
154.

Sean $X_1, X_2, \ldots$ variables independientes, cada una tomando valores $+1$ o $-1$ con probabilidades $\tfrac{1}{2}$ y $\tfrac{1}{2}$. Muestra que

$$
\sqrt{\frac{3}{n^{3}}}\sum_{k=1}^{n} kX_k \xrightarrow{D} N(0,1)
\quad \text{cuando } n \to \infty.
$$


---
155.

Encuentra la función de densidad de

$$
\sum_{r=1}^{N} X_r,
$$

donde $\{X_r : r \ge 1\}$ son independientes y tienen distribución exponencial con parámetro $\lambda$, y $N$ es geométrica con parámetro $p$ e independiente de las $X_r$.

---
156.


Sea $X$ con varianza finita no nula y función característica $\phi(t)$. Muestra que

$$
\psi(t)=-\frac{1}{\mathbb{E}(X^{2})}\frac{d^{2}\phi}{dt^{2}}
$$

es una función característica, y encuentra la distribución correspondiente.

---
157.

Sean $X$ e $Y$ con densidad conjunta

$$
f(x,y)=\frac{1}{4}\{1+xy(x^{2}-y^{2})\}, \quad |x|<1,\ |y|<1.
$$

Muestra que

$$
\phi_X(t)\phi_Y(t)=\phi_{X+Y}(t),
$$

y que $X$ e $Y$ son dependientes.

---
158.

Sea $r \ge 1$, y define

$$
\|X\|_r = \{\mathbb{E}|X|^r\}^{1/r}.
$$

Muestra que:

(a)

$$
\|cX\|_r = |c|\,\|X\|_r \quad \text{para } c \in \mathbb{R},
$$

(b)

$$
\|X+Y\|_r \le \|X\|_r + \|Y\|_r,
$$

(c)

$$
\|X\|_r = 0 \quad \text{si y sólo si } \mathbb{P}(X=0)=1.
$$

Esto equivale a decir que $\|\cdot\|_r$ es una norma en el conjunto de clases de equivalencia de variables aleatorias en un espacio de probabilidad dado con momento $r$-ésimo finito, siendo la relación de equivalencia dada por $X \sim Y$ si y sólo si $\mathbb{P}(X=Y)=1$.

---
159.

Define

$$
\langle X,Y\rangle = \mathbb{E}(XY)
$$

para variables aleatorias $X$ e $Y$ con varianza finita, y define

$$
\|X\|=\sqrt{\langle X,X\rangle}.
$$

Muestra que:

(a)

$$
\langle aX+bY, Z\rangle = a\langle X,Z\rangle + b\langle Y,Z\rangle,
$$

(b)

$$
\|X+Y\|^{2}+\|X-Y\|^{2}=2(\|X\|^{2}+\|Y\|^{2}),
$$

(la propiedad del paralelogramo),

(c) si $\langle X_i,X_j\rangle = 0$ para todo $i \ne j$, entonces

$$
\left\|\sum_{i=1}^{n} X_i\right\|^{2}=\sum_{i=1}^{n}\|X_i\|^{2}.
$$

---
160.


(a) Supón que $X_n \xrightarrow{r} X$ donde $r \ge 1$. Muestra que

$$
\mathbb{E}|X_n|^{r} \to \mathbb{E}|X|^{r}.
$$

(b) Supón que $X_n \xrightarrow{1} X$. Muestra que

$$
\mathbb{E}(X_n) \to \mathbb{E}(X).
$$
¿Es cierto el recíproco?

(c) Supón que $X_n \xrightarrow{2} X$. Muestra que

$$
\operatorname{var}(X_n) \to \operatorname{var}(X).
$$


---
161.

Convergencia dominada. Supón que $|X_n| \le Z$ para todo $n$, donde $\mathbb{E}(Z) < \infty$. Demuestra que si $X_n \xrightarrow{P} X$, entonces

$$
X_n \xrightarrow{1} X.
$$

---
162.

Da una demostración rigurosa de que

$$
\mathbb{E}(XY)=\mathbb{E}(X)\mathbb{E}(Y)
$$

para cualquier par $X,Y$ de variables aleatorias independientes no negativas en $(\Omega,\mathcal{F},\mathbb{P})$ con medias finitas.  
[Sugerencia: Para $k \ge 0$, $n \ge 1$, define $X_n = k/n$ si $k/n \le X < (k+1)/n$, y de manera similar para $Y_n$. Muestra que $X_n$ y $Y_n$ son independientes, y que $X_n \le X$, y $Y_n \le Y$. Deduce que $\mathbb{E}X_n \to \mathbb{E}X$ y $\mathbb{E}Y_n \to \mathbb{E}Y$, y también que $\mathbb{E}(X_nY_n) \to \mathbb{E}(XY)$.]



---
163.
 
(a) Supón que $X_n \xrightarrow{D} X$ y $Y_n \xrightarrow{P} c$, donde $c$ es una constante. Muestra que

$$
X_nY_n \xrightarrow{D} cX,
$$

y que

$$
X_n/Y_n \xrightarrow{D} X/c \quad \text{si } c \ne 0.
$$

(b) Supón que $X_n \xrightarrow{D} 0$ y $Y_n \xrightarrow{P} Y$, y sea $g:\mathbb{R}^2 \to \mathbb{R}$ tal que $g(x,y)$ es una función continua de $y$ para todo $x$, y $g(x,y)$ es continua en $x=0$ para todo $y$. Muestra que

$$
g(X_n,Y_n) \xrightarrow{P} g(0,Y).
$$

---
164.


Sean $X_1, X_2, \ldots$ variables aleatorias en el espacio de probabilidad $(\Omega,\mathcal{F},\mathbb{P})$. Muestra que el conjunto

$$
A=\{\omega \in \Omega:\ \text{la sucesión } X_n(\omega) \text{ converge}\}
$$

es un evento (es decir, pertenece a $\mathcal{F}$), y que existe una variable aleatoria $X$ (es decir, una función $\mathcal{F}$-medible $X:\Omega \to \mathbb{R}$) tal que $X_n(\omega)\to X(\omega)$ para $\omega \in A$.


---
165.

Sea $\{X_n\}$ una sucesión de variables aleatorias, y sea $\{c_n\}$ una sucesión de números reales que converge al límite $c$. Para convergencia casi segura, en media $r$-ésima, en probabilidad y en distribución, muestra que la convergencia de $X_n$ a $X$ implica la convergencia de $c_nX_n$ a $cX$.

---
166.

Sea $\{X_n\}$ una sucesión de variables aleatorias independientes que converge en probabilidad al límite $X$. Muestra que $X$ es casi seguramente constante.


---
167.

Sean $X_2, X_3, \ldots$ variables aleatorias independientes tales que

$$
\mathbb{P}(X_n=n)=\mathbb{P}(X_n=-n)=\frac{1}{2n\log n}, 
\qquad
\mathbb{P}(X_n=0)=1-\frac{1}{n\log n}.
$$

Muestra que esta sucesión satisface la ley débil pero no la ley fuerte, en el sentido de que

$$
n^{-1}\sum_{1}^{n} X_i
$$

converge a $0$ en probabilidad pero no casi seguramente.


---
168.

Construye una sucesión $\{X_r: r \ge 1\}$ de variables aleatorias independientes con media cero tal que

$$
n^{-1}\sum_{r=1}^{n} X_r \to -\infty \quad \text{casi seguramente, cuando } n \to \infty.
$$

---
169.

Sea $N$ un proceso de Poisson espacial con intensidad constante $\lambda$ en $\mathbb{R}^d$, donde $d \ge 2$. Sea $S$ la bola de radio $r$ centrada en el origen. Muestra que

$$
\frac{N(S)}{|S|} \to \lambda \quad \text{casi seguramente cuando } r \to \infty,
$$

donde $|S|$ es el volumen de la bola.


---
170.


Sea $X_n$ con función de densidad

$$
f_n(x)=\frac{n}{\pi(1+n^{2}x^{2})}, \quad n \ge 1.
$$

¿Con respecto a qué modos de convergencia converge $X_n$ cuando $n \to \infty$?


---
171.

(i) Supón que $X_n \xrightarrow{\text{a.s.}} X$ y $Y_n \xrightarrow{\text{a.s.}} Y$, y muestra que $X_n+Y_n \xrightarrow{\text{a.s.}} X+Y$. Muestra que el resultado correspondiente vale para la convergencia en media $r$-ésima y en probabilidad, pero no en distribución.

(ii) Muestra que si $X_n \xrightarrow{\text{a.s.}} X$ y $Y_n \xrightarrow{\text{a.s.}} Y$ entonces $X_nY_n \xrightarrow{\text{a.s.}} XY$. ¿Vale el resultado correspondiente para los otros modos de convergencia?


---
172.


Sea $g:\mathbb{R}\to\mathbb{R}$ continua. Muestra que $g(X_n)\xrightarrow{P} g(X)$ si $X_n \xrightarrow{P} X$.


---
173.

Sean $Y_1,Y_2,\ldots$ variables independientes e idénticamente distribuidas, cada una de las cuales puede tomar cualquier valor en $\{0,1,\ldots,9\}$ con probabilidad igual $\tfrac{1}{10}$. Sea

$$
X_n=\sum_{i=1}^{n} Y_i\,10^{-i}.
$$

Muestra, usando funciones características, que $X_n$ converge en distribución a la distribución uniforme en $[0,1]$. Deduce que

$$
X_n \xrightarrow{\text{a.s.}} Y
$$

para alguna variable aleatoria $Y$ que es uniforme en $[0,1]$.


---
174.

Demuestra que

$$
n^{-1}\sum_{i=1}^{n} X_i \xrightarrow{\text{a.s.}} 0
$$

siempre que las $X_i$ sean variables independientes e idénticamente distribuidas con media cero y tales que

$$
\mathbb{E}(X^{4})<\infty.
$$


---
175.

Muestra que

$$
X_n \xrightarrow{\text{a.s.}} X
$$

siempre que

$$
\sum_{n}\mathbb{E}(|X_n-X|^{r})<\infty
$$

para algún $r>0$.

---
176.


Muestra que si $X_n \xrightarrow{D} X$ entonces

$$
aX_n+b \xrightarrow{D} aX+b
$$

para cualesquiera reales $a$ y $b$.


---
177.

Si $X$ tiene media cero y varianza $\sigma^{2}$, muestra que

$$
\mathbb{P}(X \ge t)\le \frac{\sigma^{2}}{\sigma^{2}+t^{2}}
\quad \text{para } t>0.
$$

---
178.

Muestra que $X_n \xrightarrow{P} 0$ si y sólo si

$$
\mathbb{E}\!\left(\frac{|X_n|}{1+|X_n|}\right)\to 0
\quad \text{cuando } n \to \infty.
$$

---
179.

Sean $X_1, X_2, \ldots$ variables aleatorias independientes, cada $X_k$ con función de masa dada por

$$
\mathbb{P}(X_k=k)=\mathbb{P}(X_k=-k)=\frac{1}{2k^{2}},
$$

$$
\mathbb{P}(X_k=1)=\mathbb{P}(X_k=-1)=\frac{1}{2}\left(1-\frac{1}{k^{2}}\right)
\quad \text{si } k>1.
$$

Muestra que $U_n=\sum_{1}^{n} X_i$ satisface

$$
\frac{U_n}{\sqrt{n}} \xrightarrow{D} N(0,1)
$$

pero

$$
\operatorname{var}\!\left(\frac{U_n}{\sqrt{n}}\right)\to 2
\quad \text{cuando } n\to\infty.
$$

---
180.

Sean $X_1, X_2, \ldots$ variables aleatorias, y sean $N_1, N_2, \ldots$ variables aleatorias que toman valores en los enteros positivos tales que

$$
N_k \xrightarrow{P} \infty \quad \text{cuando } k \to \infty.
$$

Muestra que:

(i) si $X_n \xrightarrow{D} X$ y las $X_n$ son independientes de las $N_k$, entonces

$$
X_{N_k} \xrightarrow{D} X \quad \text{cuando } k \to \infty,
$$

(ii) si $X_n \xrightarrow{\text{a.s.}} X$, entonces

$$
X_{N_k} \xrightarrow{P} X \quad \text{cuando } k \to \infty.
$$

---
181.


(i) Si $(Y,\mathcal{F})$ es una martingala, muestra que $\mathbb{E}(Y_n)=\mathbb{E}(Y_0)$ para todo $n$.

(ii) Si $(Y,\mathcal{F})$ es una submartingala (respectivamente, supermartingala) con medias finitas, muestra que $\mathbb{E}(Y_n)\ge \mathbb{E}(Y_0)$ (respectivamente, $\mathbb{E}(Y_n)\le \mathbb{E}(Y_0)$).

---
182.


Sea $(Y,\mathcal{F})$ una martingala, y muestra que

$$
\mathbb{E}(Y_{n+m}\mid \mathcal{F}_n)=Y_n
$$

para todo $n$, $m \ge 0$.

---
183.


Sea $Z_n$ el tamaño de la $n$-ésima generación de un proceso de ramificación con $Z_0=1$, con tamaño medio de familia $\mu$ y probabilidad de extinción $\eta$. Muestra que $Z_n\mu^{-n}$ y $\eta^{Z_n}$ definen martingalas.


---
184.


Sea $\{S_n: n\ge 0\}$ un paseo aleatorio simple simétrico en los enteros con $S_0=k$. Muestra que $S_n$ y $S_n^{2}-n$ son martingalas. Haciendo supuestos similares a los de de Moivre (véase el Ejemplo (12.1.4)), encuentra la probabilidad de ruina y la duración esperada del juego para el problema de la ruina del jugador.

---
185.

Sea $(Y,\mathcal{F})$ una martingala con la propiedad de que $\mathbb{E}(Y_n^{2})<\infty$ para todo $n$. Muestra que, para $i \le j \le k$,

$$
\mathbb{E}\big((Y_k-Y_j)Y_i\big)=0,
$$

y que
$$
\mathbb{E}\big((Y_k-Y_j)^2\mid \mathcal{F}_i\big)=\mathbb{E}(Y_k^{2}\mid \mathcal{F}_i)-\mathbb{E}(Y_j^{2}\mid \mathcal{F}_i).
$$

Supón que existe $K$ tal que $\mathbb{E}(Y_n^{2})\le K$ para todo $n$. Muestra que la sucesión $\{Y_n\}$ converge en media cuadrática cuando $n\to\infty$.


---
186.


Sea $Y$ una martingala y sea $u$ una función convexa que lleva $\mathbb{R}$ en $\mathbb{R}$. Muestra que $\{u(Y_n): n\ge 0\}$ es una submartingala, siempre que $\mathbb{E}(u(Y_n)^{+})<\infty$ para todo $n$.

Muestra que $|Y_n|$, $Y_n^{2}$ y $Y_n^{+}$ constituyen submartingalas siempre que se satisfagan las condiciones de momento apropiadas.


---
187.

Urna de Pólya. Una urna contiene bolas rojas y azules, inicialmente $r$ rojas y $b$ azules, donde $rb>0$. Se extrae una bola de la urna, se anota su color, y luego se devuelve a la urna junto con una nueva bola del mismo color. Sea $R_n$ el número de bolas rojas después de $n$ operaciones de este tipo.

(a) Muestra que

$$
Y_n=\frac{R_n}{n+r+b}
$$

es una martingala que converge casi seguramente y en media.

(b) Sea $T$ el número de bolas extraídas hasta que aparece la primera bola azul, y supón que $r=b=1$. Muestra que

$$
\mathbb{E}\big((T+2)^{-1}\big)=\frac{1}{4}.
$$

(c) Supón $r=b=1$, y muestra que

$$
\mathbb{P}\!\left(Y_n \ge \frac{3}{4}\ \text{para algún } n\right)\le \frac{2}{3}.
$$


---
188.


Sea $\{(X_k,Y_k): k\ge 1\}$ una sucesión de vectores aleatorios independientes e idénticamente distribuidos tal que cada $X_k$ y $Y_k$ toma valores en el conjunto $\{-1,0,1,2,\ldots\}$. Supón que $\mathbb{E}(X_1)=\mathbb{E}(Y_1)=0$ y $\mathbb{E}(X_1Y_1)=c$, y además que $X_1$ y $Y_1$ tienen varianzas finitas y no nulas. Sean $U_0$ y $V_0$ enteros positivos, y define $(U_{n+1},V_{n+1})=(U_n,V_n)+(X_{n+1},Y_{n+1})$ para cada $n\ge 0$. Sea

$$
T=\min\{n:\ U_nV_n=0\}
$$

el primer tiempo de llegada del paseo aleatorio $(U_n,V_n)$ a los ejes de $\mathbb{R}^2$. Muestra que $\mathbb{E}(T)<\infty$ si y sólo si $c<0$, y que

$$
\mathbb{E}(T)=-\frac{\mathbb{E}(U_0V_0)}{c}
$$

en este caso. (Sugerencia: podrías mostrar que $U_nV_n-cn$ es una martingala.)

---
189.

El juego “Red Now” puede ser jugado por un solo jugador con una baraja convencional bien barajada de 52 cartas. En los tiempos $n=1,2,\ldots,52$ el jugador voltea una nueva carta y observa su color. Exactamente una vez en el juego debe decir, justo antes de mostrar una carta: “Red Now”. Gana el juego si la siguiente carta mostrada es roja. Sea $R_n$ el número de cartas rojas que permanecen boca abajo después de que se ha volteado la $n$-ésima carta. Muestra que

$$
X_n=\frac{R_n}{52-n}, \quad 0\le n<52,
$$

define una martingala. Muestra que no existe una estrategia para el jugador que resulte en una probabilidad de ganar diferente de $\tfrac{1}{2}$.


---
190.

Proceso de ramificación condicionado. Considera un proceso de ramificación cuyos tamaños de familia tienen la función de masa geométrica

$$
f(k)=qp^{k}, \quad k \ge 0,
$$

donde $\mu=p/q>1$. Sea $Z_n$ el tamaño de la $n$-ésima generación, y supone $Z_0=1$. Muestra que la distribución condicional de $Z_n/\mu^{n}$, dado que $Z_n>0$, converge cuando $n\to\infty$ a la distribución exponencial con parámetro $1-\mu^{-1}$.


---
191.

Muestra que la convergencia en distribución es equivalente a la convergencia con respecto a la métrica de Lévy.
