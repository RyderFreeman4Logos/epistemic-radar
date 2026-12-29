# Summary

本文提出Adam优化算法，结合AdaGrad和RMSProp优势，通过自适应一阶和二阶矩估计实现高效随机梯度优化。方法具有低内存需求、直观超参数及偏置校正机制，适用于非平稳目标和高维稀疏问题。理论分析证明其在线凸优化中的收敛性，实验显示在逻辑回归、多层神经网络及CNN中表现优异，优于SGD和Adagrad，并推出基于无穷范数的AdaMax变体。

Source: https://arxiv.org/pdf/1412.6980


---

# arXiv:1412.6980v9 [cs.LG] 30 Jan 2017

form of step size annealing. it does not require a stationary objective, it works with sparse gradients, and it naturally performs a rescaling of the gradient, its stepsizes are approximately bounded by the stepsize hyperparameter, section 5. Some of Adam’s advantages are that the magnitudes of parameter updates are invariant to settings; important connections to these and other stochastic optimization methods are clarified in dients, and RMSProp (Tieleman & Hinton, 2012), which works well in on-line and non-stationary of two recently popular methods: AdaGrad (Duchi et al., 2011), which works well with sparse gra-is derived from adaptive moment estimation. different parameters from estimates of first and second moments of the gradients; the name dients with little memory requirement. The method computes individual adaptive learning rates for We propose restricted to first-order methods. these cases, higher-order optimization methods are ill-suited, and discussion in this paper will be paper is on the optimization of stochastic objectives with high-dimensional parameters spaces. all such noisy objectives, efficient stochastic optimization techniques are required. The focus of this sources of noise than data subsampling, such as dropout (Hinton et al., 2012b) regularization. & Salakhutdinov, 2006; Hinton et al., 2012a; Graves et al., 2013). stories, such as recent advances in deep learning (Deng et al., 2013; Krizhevsky et al., 2012; Hinton as an efficient and effective optimization method that was central in many machine learning success w.r.t.subsamples of data; in this case optimization can be made more efficient by taking gradient steps For example, many objective functions are composed of a sum of subfunctions evaluated at different computational complexity as just evaluating the function. Often, objective functions are stochastic. method, since the computation of first-order partial derivatives w.r.t. all the parameters is of the same function is differentiable w.r.t. its parameters, gradient descent is a relatively efficient optimization ized objective function requiring maximization or minimization with respect to its parameters. If the engineering. Many problems in these fields can be cast as the optimization of some scalar parameter-Stochastic gradient-based optimization is of core practical importance in many fields of science and 1 A Published as a conference paper at ICLR 2015

Equal contribution. Author ordering determined by coin flip over a Google Hangout. *∗* I DAM individual subfunctions, i.e.NTRODUCTION we discuss practice and compares favorably to other stochastic optimization methods. Finally, optimization framework. Empirical results demonstrate that Adam works well in gence rate that is comparable to the best known results under the online convex vergence properties of the algorithm and provide a regret bound on the conver-on which tations and typically require little tuning. Some connections to related algorithms, very noisy and/or sparse gradients. The hyper-parameters have intuitive interpre-The method is also appropriate for non-stationary objectives and problems with and is well suited for problems that are large in terms of data and/or parameters. has little memory requirements, is invariant to diagonal rescaling of the gradients, ments. The method is straightforward to implement, is computationally efficient, stochastic objective functions, We introduce *Adam*: A M

, a method for efficient stochastic optimization that only requires first-order gra-*Adam* University of Amsterdam, OpenAI *AdaMax* dpkingma@openai.com *Adam* Diederik P. KingmaETHOD FOR was inspired, are discussed. We also analyze the theoretical con-, a variant of, an algorithm for first-order gradient-based optimization of

##### stochastic gradient descent (SGD) or ascent.

*Adam* based on adaptive estimates of lower-order mo- A BSTRACT*S based on the infinity norm.TOCHASTIC Our method is designed to combine the advantages

jimmy@psi.utoronto.ca University of Toronto Jimmy Lei Ba Objectives may also have other O

### PTIMIZATION

##### SGD proved itself ∗

*Adam* For In

Published as a conference paper at ICLR 2015

Algorithm 1: *Adam*, our proposed algorithm for stochastic optimization. See section 2 for details, and for a slightly more efficient (but less clear) order of computation. *gt* 2 indicates the elementwise square *gt⊙ gt*. Good default settings for the tested machine learning problems are *α* = 0*.*001, *β₁* = 0*.*9, *β₂* = 0*.*999 and *ϵ* = 10 *−*8. All operations on vectors are element-wise. With *β₁* *t* and *β₂* *t* we denote *β₁* and *β₂* to the power *t*. Require: *α*: Stepsize Require: *β₁,β₂ ∈* [0*,*1): Exponential decay rates for the moment estimates Require: *f* (*θ*): Stochastic objective function with parameters *θ* Require: *θ₀*: Initial parameter vector st

|m₀ ← 0 (Initialize 1||moment vector)||
|---|---|---|---|
|v₀ ← 0 (Initialize 2 t ← 0 (Initialize timestep) while θ not converged do t ← t + 1||moment vector)||
|g ←∇|f (θ) (Get gradients w.r.t. stochastic objective at timestep t)|||
|m ← β₁ · m|+ (1 − β₁) · g||(Update biased first moment estimate)|
|v ← β₂ · v|+ (1 − β₂) · g||(Update biased second raw moment estimate)|
|m ̂ ← m|/(1 − β₁) (Compute bias-corrected first moment estimate)|||
|v̂ ← v|) (Compute bias-corrected second raw moment estimate)|√||
|θ ← θ end while return θ|− α · m ̂|/(v̂ + ϵ) (Update parameters)||

nd

*t*

*t θ t t−*1 *t t−*1 *t* *t t−*1 *t* 2

*t t* *t*

*t t/*(1 *− β₂* *t*

*t t−*1 *t t*

*t*(Resulting parameters)

In section 2 we describe the algorithm and the properties of its update rule. Section 3 explains our initialization bias correction technique, and section 4 provides a theoretical analysis of Adam’s convergence in online convex programming. Empirically, our method consistently outperforms other methods for a variety of models and datasets, as shown in section 6. Overall, we show that Adam is a versatile algorithm that scales to large-scale high-dimensional machine learning problems.

#### 2 ALGORITHM

See algorithm 1 for pseudo-code of our proposed algorithm *Adam*. Let *f* (*θ*) be a noisy objec- tive function: a stochastic scalar function that is differentiable w.r.t. parameters *θ*. We are in- terested in minimizing the expected value of this function, E[*f* (*θ*)] w.r.t. its parameters *θ*. With *f₁*(*θ*)*,...,,fT*(*θ*) we denote the realisations of the stochastic function at subsequent timesteps 1*,...,T*. The stochasticity might come from the evaluation at random subsamples (minibatches) of datapoints, or arise from inherent function noise. With *gt*= *∇θft*(*θ*) we denote the gradient, i.e. the vector of partial derivatives of *ft*, w.r.t *θ* evaluated at timestep *t*.

The algorithm updates exponential moving averages of the gradient (*mt*) and the squared gradient (*vt*) where the hyper-parameters *β₁,β₂ ∈* [0*,*1) control the exponential decay rates of these moving averages. The moving averages themselves are estimates of the 1 st moment (the mean) and the 2 nd raw moment (the uncentered variance) of the gradient. However, these moving averages are initialized as (vectors of) 0’s, leading to moment estimates that are biased towards zero, especially during the initial timesteps, and especially when the decay rates are small (i.e. the *β*s are close to 1). The good news is that this initialization bias can be easily counteracted, resulting in bias-corrected estimates *m*̂*t*and *v*̂*t*. See section 3 for more details.

Note that the efficiency of algorithm 1 can, at the expense of clarity, be improved upon by changing the order of computation, e.g. by replacing the last three lines in the loop with the following lines: √ *t t√* *αt*= *α ·* 1 *− β₂/*(1 *− β₁*) and *θt← θt−*1*− αt· mt/*( *vt*+ ˆ*ϵ*).

2.1 ADAM’S UPDATE RULE An important property of Adam’s update rule is its careful choice of stepsizes. Assuming *√ ϵ* = 0, the effective step taken in parameter space at timestep
*√* *t* is ∆*t*= *α · m*̂*t/ v*̂*t*. The effective stepsize has *√* two upper bounds: *|*∆*t|≤ α ·* (1 *− β₁*)*/* 1 *− β₂* in the case (1 *− β₁*) *>* 1 *− β₂*, and *|*∆*t|≤ α*

otherwise. The first case only happens in the most severe case of sparsity: when a gradient has been zero at all timesteps except at the current timestep. For less sparse cases, the effective stepsize *√ √* will be smaller. When (1 *− β₁*) = 1 *− β₂* we have that *√* *|m*̂*t/ v*̂*t| <* √1 therefore *|*∆*t| < α*. In more common scenarios, we will have that *m*̂*t/ v*̂*t≈±*1 since *|*E[*g*]*/* E[*g²*]*|≤* 1. The effective magnitude of the steps taken in parameter space at each timestep are approximately bounded by the stepsize setting *α*, i.e., *|*∆*t|* / *α*. This can be understood as establishing a *trust region* around the current parameter value, beyond which the current gradient estimate does not provide sufficient information. This typically makes it relatively easy to know the right scale of *α* in advance. For many machine learning models, for instance, we often know in advance that good optima are with high probability within some set region in parameter space; it is not uncommon, for example, to have a prior distribution over the parameters. Since *α* sets (an upper bound of) the magnitude of steps in parameter space, we can often deduce the right order of magnitude of *α* such that optima can be reached from *θ₀* within some number of iterations. *√* With a slight abuse of terminology, we will call the ratio *m*̂*t/ v*̂*t*the *signal-to-noise* ratio (*SNR*). With a smaller SNR the effective stepsize ∆*t*will be closer to zero. This is a desirable property, since a smaller SNR means that there is greater uncertainty about whether the direction of *m*̂*t*corresponds to the direction of the true gradient. For example, the SNR value typically becomes closer to 0 towards an optimum, leading to smaller effective steps in parameter space: a form of automatic annealing. The effective stepsize ∆*t*is also invariant to the scale of the gradients; rescaling the gradients *√ g* with factor*√c* will scale *m*̂*t* with a factor *c* and *v*̂*t*with a factor *c²*, which cancel out: (*c · m*̂*t*)*/*( *c² · v*̂*t*) = *m*̂*t/ v*̂*t*.

#### 3 INITIALIZATION BIAS CORRECTION

As explained in section 2, Adam utilizes initialization bias correction terms. We will here derive the term for the second moment estimate; the derivation for the first moment estimate is completely analogous. Let *g* be the gradient of the stochastic objective *f*, and we wish to estimate its second raw moment (uncentered variance) using an exponential moving average of the squared gradient, with decay rate *β₂*. Let *g₁,...,gT*be the gradients at subsequent timesteps, each a draw from an underlying gradient distribution *gt∼ p*(*gt*). Let us initialize the exponential moving average as *v₀* = 0 (a vector of zeros). First note that the update at timestep *t* of the exponential moving average *v* *t*= *β₂ · vt−*1+ (1 *− β₂*)*· gt* 2 (where *gt* 2 indicates the elementwise square *gt⊙ gt*) can be written as a function of the gradients at all previous timesteps:

∑*t* *v* *t*= (1 *− β₂*) *β₂* *t−i* *· gi* 2

(1)
*i*=1

We wish to know how E[*vt*], the expected value of the exponential moving average at timestep *t*, relates to the true second moment E[*gt* 2], so we can correct for the discrepancy between the two. Taking expectations of the left-hand and right-hand sides of eq. (1): [ *t*] ∑ E[*vt*] = E (1 *− β₂*) *β₂* *t−i* *· gi* 2

(2)
*i*=1 ∑*t* = E[*gt* 2] *·* (1 *− β₂*) *β₂* *t−i* + *ζ* (3) *i*=1 = E[*gt* 2] *·* (1 *− β₂* *t* ) + *ζ* (4)

where *ζ* = 0 if the true second moment E[*gi* 2] is stationary; otherwise *ζ* can be kept small since the exponential decay rate *β₁* can (and should) be chosen such that the exponential moving average assigns small weights to gradients too far in the past. What is left is the term (1 *− β₂* *t* ) which is caused by initializing the running average with zeros. In algorithm 1 we therefore divide by this term to correct the initialization bias.

In case of sparse gradients, for a reliable estimate of the second moment one needs to average over many gradients by chosing a small value of *β₂*; however it is exactly this case of small *β₂* where a lack of initialisation bias correction would lead to initial steps that are much larger.

#### 4 CONVERGENCE ANALYSIS

We analyze the convergence of Adam using the online learning framework proposed in (Zinkevich,

2003). Given an arbitrary, unknown sequence of convex cost functions *f₁*(*θ*), *f₂*(*θ*),..., *fT*(*θ*). At each time *t*, our goal is to predict the parameter *θt*and evaluate it on a previously unknown cost function *ft*. Since the nature of the sequence is unknown in advance, we evaluate our algorithm using the regret, that is the sum of all the previous difference between the online prediction *ft*(*θt*) and the best fixed point parameter *ft*(*θ*
*∗* ) from a feasible set *X* for all the previous steps. Concretely, the regret is defined as:

∑ *T* *R*(*T*) = [*ft*(*θt*) *− ft*(*θ* *∗*

)] (5)
*t*=1 *∗* ∑*T√* where *θ* = arg min*θ∈X t*=1*ft*(*θ*). We show Adam has *O*( *T*) regret bound and a proof is given in the appendix. Our result is comparable to the best known bound for this general convex online learning problem. We also use some definitions simplify our notation, where *gt*, *∇ft*(*θt*) and *gt,i* as the *i* th element. We define *g*1: *t,i∈* R *t* as a vector that contains the *i* th dimension of the gradients 12 2 over all iterations till *t*, *g*1: *t,i*= [*g₁,i,g₂,i, ··· ,gt,i*]. Also, we define *γ*,*√ββ*. Our following *−*12 theorem holds when the learning rate *αt*is decaying at a rate of *t* and first moment running average coefficient *β₁,t*decay exponentially with *λ*, that is typically close to 1, e.g. 1 *−* 10 *−*8. Theorem 4.1. *Assume that the function fthas bounded gradients, ‖∇ft*(*θ*)*‖*2*≤ G, ‖∇ft*(*θ*)*‖∞≤* *G∞for all θ ∈ R* *d* *and distance between any θtgenerated by Adam is bounded, ‖θn− θm‖*2*≤ D,* 12 2 *αt* *‖θm− θn‖∞≤ D∞for any m,n ∈{*1*,...,T}, and β₁, β₂ ∈* [0*,*1) *satisfy√ββ<* 1*. Let αt=√* *and β₁,t*= *β₁λ* *t−*1 *,λ ∈* (0*,*1)*. Adam achieves the following guarantee, for all T ≥* 1*.*

2 ∑ √*d*∑*d*∑*d* 2 *√* *D α*(1 + *β₁*)*G∞D∞G∞*1 *− β₂* *R*(*T*) *≤ T v*̂*T,i*+ *√* 2 *‖g*1: *T,i‖*2+ 2 2*α*(1 *− β₁*) *i*=1 (1 *− β₁*) 1 *− β₂*(1 *− γ*) *i*=1 *i*=1 2*α*(1 *− β₁*)(1 *− λ*)

Our Theorem 4.1 implies when the data features are sparse and bounded gradients, the *√* sum- ∑*d* mation term can be much smaller than its upper bound*i*=1*‖g*1: *T,i‖*2*<< dG∞T* and ∑*d*√ *√* *i*=1*T v*̂*T,i<< dG∞T*, in particular if the class of function and data features are in the form of ∑ section 1.2 in (Duchi et al., 2011). Their results for the expected value E[ *d* *i*=1*‖g*1: *T,i‖*2] also apply *√* to Adam. In particular, the adaptive method, such as Adam and Adagrad, can achieve *√* *O*(log*d T*), an improvement over *O*( *dT*) for the non-adaptive method. Decaying *β₁,t*towards zero is impor- tant in our theoretical analysis and also matches previous empirical findings, e.g. (Sutskever et al.,

2013) suggests reducing the momentum coefficient in the end of training can improve convergence. Finally, we can show the average regret of Adam converges, Corollary 4.2. *Assume that the function fthas bounded gradients, ‖∇ft*(*θ*)*‖*2*≤ G, ‖∇ft*(*θ*)*‖∞≤* *G∞for all θ ∈ R*
*d* *and distance between any θtgenerated by Adam is bounded, ‖θn− θm‖*2*≤ D,* *‖θm− θn‖∞≤ D∞for any m,n ∈ {*1*,...,T}. Adam achieves the following guarantee, for all* *T ≥* 1*.* *R*(*T*) 1 = *O*( *√*) *T T*

∑*d√* This result can be obtained by using Theorem 4.1 and*i*=1*‖g*1: *T,i‖*2*≤ dG∞T*. Thus, lim*T →∞ R* ( *TT* ) = 0.

#### 5 RELATED WORK

Optimization methods bearing a direct relation to Adam are RMSProp (Tieleman & Hinton, 2012; Graves, 2013) and AdaGrad (Duchi et al., 2011); these relationships are discussed below. Other stochastic optimization methods include vSGD (Schaul et al., 2012), AdaDelta (Zeiler, 2012) and the natural Newton method from Roux & Fitzgibbon (2010), all setting stepsizes by estimating curvature

from first-order information. The Sum-of-Functions Optimizer (SFO) (Sohl-Dickstein et al., 2014) is a quasi-Newton method based on minibatches, but (unlike Adam) has memory requirements linear in the number of minibatch partitions of a dataset, which is often infeasible on memory-constrained systems such as a GPU. Like natural gradient descent (NGD) (Amari, 1998), Adam employs a preconditioner that adapts to the geometry of the data, since *v*̂*t*is an approximation to the diagonal of the Fisher information matrix (Pascanu & Bengio, 2013); however, Adam’s preconditioner (like AdaGrad’s) is more conservative in its adaption than vanilla NGD by preconditioning with the square root of the inverse of the diagonal Fisher information matrix approximation.

RMSProp: An optimization method closely related to Adam is RMSProp (Tieleman & Hinton,

2012). A version with momentum has sometimes been used (Graves, 2013). There are a few impor- tant differences between RMSProp with momentum and Adam: RMSProp with momentum gener- ates its parameter updates using a momentum on the rescaled gradient, whereas Adam updates are directly estimated using a running average of first and second moment of the gradient. RMSProp also lacks a bias-correction term; this matters most in case of a value of *β₂* close to 1 (required in case of sparse gradients), since in that case not correcting the bias leads to very large stepsizes and often divergence, as we also empirically demonstrate in section 6.4. AdaGrad: An algorithm that works well for sparse gradients is AdaGrad (Duchi et al., 2011). Its
√ ∑*ti* 2 basic version updates parameters as *θt*+1= *θt− α · gt/*=1*gt*. Note that if we choose *β₂* to be *−*1 ∑*ti* 2 infinitesimally close to 1 from below, then lim*β*2 *→*1*v*̂*t*= *t ·*=1*gt*. AdaGrad corresponds to a version of Adam with *β₁* = 0, infinitesimal (1 *− β₂*) and a replacement of *α* by an annealed version √ *−*1*/*2 *−*1*/*2 √ *−*1*/*2 ∑*ti* 2 *αt*= *α · t*, namely *θt− α · t · m*̂*t/* lim*β*2 *→*1*v*̂*t*= *θt− α · t · gt/ t−*1*·*=1*gt*= √∑ *θ* *t− α · gt/* *ti* =1*gt* 2. Note that this direct correspondence between Adam and Adagrad does not hold when removing the bias-correction terms; without bias correction, like in RMSProp, a *β₂* infinitesimally close to 1 would lead to infinitely large bias, and infinitely large parameter updates.

#### 6 EXPERIMENTS

To empirically evaluate the proposed method, we investigated different popular machine learning models, including logistic regression, multilayer fully connected neural networks and deep convolu- tional neural networks. Using large models and datasets, we demonstrate Adam can efficiently solve practical deep learning problems.

We use the same parameter initialization when comparing different optimization algorithms. The hyper-parameters, such as learning rate and momentum, are searched over a dense grid and the results are reported using the best hyper-parameter setting.

6.1 EXPERIMENT: LOGISTIC REGRESSION We evaluate our proposed method on L2-regularized multi-class logistic regression using the MNIST dataset. Logistic regression has a well-studied convex objective, making it suitable for comparison of different optimizers without worrying about local minimum issues. The stepsize
*√* *α* in our logistic regression experiments is adjusted by 1*/ t* decay, namely *αt*=*√* *αt* that matches with our theorat- ical prediction from section 4. The logistic regression classifies the class label directly on the 784 dimension image vectors. We compare Adam to accelerated SGD with Nesterov momentum and Adagrad using minibatch size of 128. According to Figure 1, we found that the Adam yields similar convergence as SGD with momentum and both converge faster than Adagrad.

As discussed in (Duchi et al., 2011), Adagrad can efficiently deal with sparse features and gradi- ents as one of its main theoretical results whereas SGD is low at learning rare features. Adam with *√* 1*/ t* decay on its stepsize should theoratically match the performance of Adagrad. We examine the sparse feature problem using IMDB movie review dataset from (Maas et al., 2011). We pre-process the IMDB movie reviews into bag-of-words (BoW) feature vectors including the first 10,000 most frequent words. The 10,000 dimension BoW feature vector for each review is highly sparse. As sug- gested in (Wang & Manning, 2013), 50% dropout noise can be applied to the BoW features during

0.7 MNIST Logistic Regression
0.50 IMDB BoW feature Logistic Regression
AdaGrad Adagrad+dropout SGDNesterov RMSProp+dropout Adam 0.45 SGDNesterov+dropout

0.6
Adam+dropout

0.40
0.5
0.35
training cost

0.4 training cost
0.30
0.3
0.25
0.20 5 10 15 20 25 30 35 40 45
0.200 20 40 60 80 100 120 140 160
iterations over entire dataset iterations over entire dataset

Figure 1: Logistic regression training negative log likelihood on MNIST images and IMDB movie

reviews with 10,000 bag-of-words (BoW) feature vectors.

training to prevent over-fitting. In figure 1, Adagrad outperforms SGD with Nesterov momentum by a large margin both with and without dropout noise. Adam converges as fast as Adagrad. The empirical performance of Adam is consistent with our theoretical findings in sections 2 and 4. Sim- ilar to Adagrad, Adam can take advantage of sparse features and obtain faster convergence rate than normal SGD with momentum.

6.2 EXPERIMENT: MULTI-LAYER NEURAL NETWORKS Multi-layer neural network are powerful models with non-convex objective functions. Although our convergence analysis does not apply to non-convex problems, we empirically found that Adam often outperforms other methods in such cases. In our experiments, we made model choices that are consistent with previous publications in the area; a neural network model with two fully connected hidden layers with 1000 hidden units each and ReLU activation are used for this experiment with minibatch size of 128. First, we study different optimizers using the standard deterministic cross-entropy objective func- tion with *L₂* weight decay on the parameters to prevent over-fitting. The sum-of-functions (SFO) method (Sohl-Dickstein et al., 2014) is a recently proposed quasi-Newton method that works with minibatches of data and has shown good performance on optimization of multi-layer neural net- works. We used their implementation and compared with Adam to train such models. Figure 2 shows that Adam makes faster progress in terms of both the number of iterations and wall-clock time. Due to the cost of updating curvature information, SFO is 5-10x slower per iteration com- pared to Adam, and has a memory requirement that is linear in the number minibatches. Stochastic regularization methods, such as dropout, are an effective way to prevent over-fitting and often used in practice due to their simplicity. SFO assumes deterministic subfunctions, and indeed failed to converge on cost functions with stochastic regularization. We compare the effectiveness of Adam to other stochastic first order methods on multi-layer neural networks trained with dropout noise. Figure 2 shows our results; Adam shows better convergence than other methods.
6.3 EXPERIMENT: CONVOLUTIONAL NEURAL NETWORKS Convolutional neural networks (CNNs) with several layers of convolution, pooling and non-linear units have shown considerable success in computer vision tasks. Unlike most fully connected neural nets, weight sharing in CNNs results in vastly different gradients in different layers. A smaller learning rate for the convolution layers is often used in practice when applying SGD. We show the effectiveness of Adam in deep CNNs. Our CNN architecture has three alternating stages of 5x5 convolution filters and 3x3 max pooling with stride of 2 that are followed by a fully connected layer of 1000 rectified linear hidden units (ReLU’s). The input image are pre-processed by whitening, and

-1 MNIST Multilayer Neural Network + dropout AdaGrad RMSProp SGDNesterov AdaDelta Adam

training cost 10-2

0 50 100 150 200 iterations over entire dataset

(a) (b)
Figure 2: Training of multilayer neural networks on MNIST images. (a) Neural networks using

dropout stochastic regularization. (b) Neural networks with deterministic cost function. We compare with the sum-of-functions (SFO) optimizer (Sohl-Dickstein et al., 2014)

CIFAR10 ConvNet First 3 Epoches CIFAR10 ConvNet

3.0
AdaGrad AdaGrad 102 AdaGrad+dropout AdaGrad+dropout SGDNesterov SGDNesterov

2.5SGDNesterov+dropout SGDNesterov+dropout
101 Adam Adam Adam+dropout Adam+dropout

2.0 100
10-1 training cost1.5 training cost

10-2

1.0
10-3

0.5 10-40 5
0.0 0.5 1.0 1.5 2.0 2.5 3.0 10 15 20 25 30 35 40 45 iterations over entire dataset iterations over entire dataset
Figure 3: Convolutional neural networks training cost. (left) Training cost for the first three epochs.

(right) Training cost over 45 epochs. CIFAR-10 with c64-c64-c128-1000 architecture.

dropout noise is applied to the input layer and fully connected layer. The minibatch size is also set to 128 similar to previous experiments.

Interestingly, although both Adam and Adagrad make rapid progress lowering the cost in the initial stage of the training, shown in Figure 3 (left), Adam and SGD eventually converge considerably faster than Adagrad for CNNs shown in Figure 3 (right). We notice the second moment estimate *v*̂*t* vanishes to zeros after a few epochs and is dominated by the *ϵ* in algorithm 1. The second moment estimate is therefore a poor approximation to the geometry of the cost function in CNNs comparing to fully connected network from Section 6.2. Whereas, reducing the minibatch variance through the first moment is more important in CNNs and contributes to the speed-up. As a result, Adagrad converges much slower than others in this particular experiment. Though Adam shows marginal improvement over SGD with momentum, it adapts learning rate scale for different layers instead of hand picking manually as in SGD.

*β₂=0.99 β₂=0.999 β₂=0.9999 β₂=0.99 β₂=0.999 β₂=0.9999*

*β₁=0*

*β₁=0.9* Loss

log₁₀(α)

(a) after 10 epochs (b) after 100 epochs
Figure 4: Effect of bias-correction terms (red line) versus no bias correction terms (green line)

after 10 epochs (left) and 100 epochs (right) on the loss (y-axes) when learning a Variational Auto- Encoder (VAE) (Kingma & Welling, 2013), for different settings of stepsize *α* (x-axes) and hyper- parameters *β₁* and *β₂*.

6.4 EXPERIMENT: BIAS-CORRECTION TERM We also empirically evaluate the effect of the bias correction terms explained in sections 2 and 3. Discussed in section 5, removal of the bias correction terms results in a version of RMSProp (Tiele- man & Hinton, 2012) with momentum. We vary the *β₁* and *β₂* when training a variational auto- encoder (VAE) with the same architecture as in (Kingma & Welling, 2013) with a single hidden layer with 500 hidden units with softplus nonlinearities and a 50-dimensional spherical Gaussian latent variable. We iterated over a broad range of hyper-parameter choices, i.e. *β₁ ∈* [0*,*0*.*9] and *β₂ ∈* [0*.*99*,*0*.*999*,*0*.*9999], and log₁₀(*α*) *∈* [*−*5*,..., −*1]. Values of *β₂* close to 1, required for robust- ness to sparse gradients, results in larger initialization bias; therefore we expect the bias correction term is important in such cases of slow decay, preventing an adverse effect on optimization. In Figure 4, values *β₂* close to 1 indeed lead to instabilities in training when no bias correction term was present, especially at first few epochs of the training. The best results were achieved with small values of (1*− β₂*) and bias correction; this was more apparent towards the end of optimization when gradients tends to become sparser as hidden units specialize to specific patterns. In summary, Adam performed equal or better than RMSProp, regardless of hyper-parameter setting.
#### 7 EXTENSIONS

7.1 ADAMAX In Adam, the update rule for individual weights is to scale their gradients inversely proportional to a (scaled) *L²* norm of their individual current and past gradients. We can generalize the *L²* norm based update rule to a *L*
*p* norm based update rule. Such variants become numerically unstable for large

*p*. However, in the special case where we let *p → ∞*, a surprisingly simple and stable algorithm emerges; see algorithm 2. We’ll now derive the algorithm. Let, in case of the *L*
*p* norm, the stepsize 1*/p* at time *t* be inversely proportional to *vt*, where:

*v* *t*= *β₂* *p* *v* *t−*1+ (1 *− β₂* *p* )*|gt|* *p*

(6)
*p* ∑*t* *p*(*t−i*) = (1 *− β₂*) *β₂ ·|gi|* *p*

(7)
*i*=1

Algorithm 2: *AdaMax*, a variant of Adam based on the infinity norm. See section 7.1 for details. Good default settings for the tested machine learning problems are *α* = 0*.*002, *β₁* = 0*.*9 and *t t* *β₂* = 0*.*999. With *β₁* we denote *β₁* to the power *t*. Here, (*α/*(1 *− β₁*)) is the learning rate with the bias-correction term for the first moment. All operations on vectors are element-wise. Require: *α*: Stepsize Require: *β₁,β₂ ∈* [0*,*1): Exponential decay rates Require: *f* (*θ*): Stochastic objective function with parameters *θ* Require: *θ₀*: Initial parameter vector st *m₀ ←* 0 (Initialize 1 moment vector) *u₀ ←* 0 (Initialize the exponentially weighted infinity norm) *t ←* 0 (Initialize timestep) while *θt*not converged do *t ← t* + 1 *gt←∇θft*(*θt−*1) (Get gradients w.r.t. stochastic objective at timestep *t*) *mt← β₁ · mt−*1+ (1 *− β₁*) *· gt*(Update biased first moment estimate) *ut←* max(*β₂ · ut−*1*, |gt|*) (Update the exponentially weighted infinity norm) *t* *θt← θt−*1*−* (*α/*(1 *− β₁*)) *· mt/ut*(Update parameters) end while return *θt*(Resulting parameters)

*p* Note that the decay term is here equivalently parameterised as *β₂* instead of *β₂*. Now let *p →∞*, 1*/p* and define *ut*= lim*p→∞*(*vt*), then:

|(||)|
|---|---|---|
||t p p(t−i)|1/p i p|
||i=1 t|1/p|
|p|1/p p(t−i)|i p|
||i=1||
|t|(t−i)|1/p|
|i=1|i||

∑ 1*/p* *ut*= lim (*vt*) = lim (1 *− β₂*) *β₂ ·|g |* (8) *p→∞ p→∞* () ∑ = lim (1 *− β₂*) *β₂ ·|g |* (9) *p→∞* () ∑ ()*p* = lim *β₂ ·|g |* (10) *p→∞* () *t−*1 *t−*2 = max *β₂ |g₁|,β₂ |g₂|,...,β₂|gt−*1*|, |gt|* (11)

Which corresponds to the remarkably simple recursive formula:

*ut*= max(*β₂ · ut−*1*, |gt|*) (12)

with initial value *u₀* = 0. Note that, conveniently enough, we don’t need to correct for initialization bias in this case. Also note that the magnitude of parameter updates has a simpler bound with AdaMax than Adam, namely: *|*∆*t|≤ α*.

7.2 TEMPORAL AVERAGING Since the last iterate is noisy due to stochastic approximation, better generalization performance is often achieved by averaging. Previously in Moulines & Bach (2011), Polyak-Ruppert averaging (Polyak & Juditsky, 1992; Ruppert, 1988) has been shown to improve the convergence of standard
∑*n* 1 SGD, where*θ*¯*t*=*k*=1*θk*. Alternatively, an exponential moving average over the parameters can *t* be used, giving higher weight to more recent parameter values. This can be trivially implemented by adding one line to the inner loop of algorithms 1 and 2: *θ*¯*t← β₂ · θ*¯*t−*1+ (1*− β₂*)*θt*, with *θ*¯0= 0. *t* Initalization bias can again be corrected by the estimator *θ*̂*t*= *θ*¯*t/*(1 *− β₂*).

#### 8 CONCLUSION

We have introduced a simple and computationally efficient algorithm for gradient-based optimiza- tion of stochastic objective functions. Our method is aimed towards machine learning problems with

large datasets and/or high-dimensional parameter spaces. The method combines the advantages of two recently popular optimization methods: the ability of AdaGrad to deal with sparse gradients, and the ability of RMSProp to deal with non-stationary objectives. The method is straightforward to implement and requires little memory. The experiments confirm the analysis on the rate of con- vergence in convex problems. Overall, we found Adam to be robust and well-suited to a wide range of non-convex optimization problems in the field machine learning.

#### 9 ACKNOWLEDGMENTS

This paper would probably not have existed without the support of Google Deepmind. We would like to give special thanks to Ivo Danihelka, and Tom Schaul for coining the name Adam. Thanks to Kai Fan from Duke University for spotting an error in the original AdaMax derivation. Experiments in this work were partly carried out on the Dutch national e-infrastructure with the support of SURF Foundation. Diederik Kingma is supported by the Google European Doctorate Fellowship in Deep Learning.

#### REFERENCES

Amari, Shun-Ichi. Natural gradient works efficiently in learning. *Neural computation*, 10(2):251–276, 1998.

Deng, Li, Li, Jinyu, Huang, Jui-Ting, Yao, Kaisheng, Yu, Dong, Seide, Frank, Seltzer, Michael, Zweig, Geoff, He, Xiaodong, Williams, Jason, et al. Recent advances in deep learning for speech research at microsoft. *ICASSP 2013*, 2013.

Duchi, John, Hazan, Elad, and Singer, Yoram. Adaptive subgradient methods for online learning and stochastic optimization. *The Journal of Machine Learning Research*, 12:2121–2159, 2011.

Graves, Alex. Generating sequences with recurrent neural networks. *arXiv preprint arXiv:1308.0850*, 2013.

Graves, Alex, Mohamed, Abdel-rahman, and Hinton, Geoffrey. Speech recognition with deep recurrent neural networks. In *Acoustics, Speech and Signal Processing (ICASSP), 2013 IEEE International Conference on*, pp. 6645–6649. IEEE, 2013.

Hinton, G.E. and Salakhutdinov, R.R. Reducing the dimensionality of data with neural networks. *Science*, 313 (5786):504–507, 2006.

Hinton, Geoffrey, Deng, Li, Yu, Dong, Dahl, George E, Mohamed, Abdel-rahman, Jaitly, Navdeep, Senior, Andrew, Vanhoucke, Vincent, Nguyen, Patrick, Sainath, Tara N, et al. Deep neural networks for acoustic modeling in speech recognition: The shared views of four research groups. *Signal Processing Magazine,* *IEEE*, 29(6):82–97, 2012a.

Hinton, Geoffrey E, Srivastava, Nitish, Krizhevsky, Alex, Sutskever, Ilya, and Salakhutdinov, Ruslan R. Im- proving neural networks by preventing co-adaptation of feature detectors. *arXiv preprint arXiv:1207.0580*, 2012b.

Kingma, Diederik P and Welling, Max. Auto-Encoding Variational Bayes. In *The 2nd International Conference* *on Learning Representations (ICLR)*, 2013.

Krizhevsky, Alex, Sutskever, Ilya, and Hinton, Geoffrey E. Imagenet classification with deep convolutional neural networks. In *Advances in neural information processing systems*, pp. 1097–1105, 2012.

Maas, Andrew L, Daly, Raymond E, Pham, Peter T, Huang, Dan, Ng, Andrew Y, and Potts, Christopher. Learning word vectors for sentiment analysis. In *Proceedings of the 49th Annual Meeting of the Association* *for Computational Linguistics: Human Language Technologies-Volume 1*, pp. 142–150. Association for Computational Linguistics, 2011.

Moulines, Eric and Bach, Francis R. Non-asymptotic analysis of stochastic approximation algorithms for machine learning. In *Advances in Neural Information Processing Systems*, pp. 451–459, 2011.

Pascanu, Razvan and Bengio, Yoshua. Revisiting natural gradient for deep networks. *arXiv preprint* *arXiv:1301.3584*, 2013.

Polyak, Boris T and Juditsky, Anatoli B. Acceleration of stochastic approximation by averaging. *SIAM Journal* *on Control and Optimization*, 30(4):838–855, 1992.

Roux, Nicolas L and Fitzgibbon, Andrew W. A fast natural newton method. In *Proceedings of the 27th* *International Conference on Machine Learning (ICML-10)*, pp. 623–630, 2010.

Ruppert, David. Efficient estimations from a slowly convergent robbins-monro process. Technical report, Cornell University Operations Research and Industrial Engineering, 1988.

Schaul, Tom, Zhang, Sixin, and LeCun, Yann. No more pesky learning rates. *arXiv preprint arXiv:1206.1106*,

2012.
Sohl-Dickstein, Jascha, Poole, Ben, and Ganguli, Surya. Fast large-scale optimization by unifying stochas- tic gradient and quasi-newton methods. In *Proceedings of the 31st International Conference on Machine* *Learning (ICML-14)*, pp. 604–612, 2014.

Sutskever, Ilya, Martens, James, Dahl, George, and Hinton, Geoffrey. On the importance of initialization and momentum in deep learning. In *Proceedings of the 30th International Conference on Machine Learning* *(ICML-13)*, pp. 1139–1147, 2013.

Tieleman, T. and Hinton, G. Lecture 6.5 - RMSProp, COURSERA: Neural Networks for Machine Learning. Technical report, 2012.

Wang, Sida and Manning, Christopher. Fast dropout training. In *Proceedings of the 30th International Confer-* *ence on Machine Learning (ICML-13)*, pp. 118–126, 2013.

Zeiler, Matthew D. Adadelta: An adaptive learning rate method. *arXiv preprint arXiv:1212.5701*, 2012.

Zinkevich, Martin. Online convex programming and generalized infinitesimal gradient ascent. 2003.

#### 10 APPENDIX

10.1 CONVERGENCE PROOF Definition 10.1. *A function f* : *R*
*d* *→ R is convex if for all x, y ∈ R* *d* *, for all λ ∈* [0*,*1]*,*

*λf*(*x*) + (1 *− λ*)*f* (*y*) *≥ f*(*λx* + (1 *− λ*)*y*)

Also, notice that a convex function can be lower bounded by a hyperplane at its tangent. Lemma 10.2. *If a function f* : *R* *d* *→ R is convex, then for all x, y ∈ R* *d* *,*

*f* (*y*) *≥ f*(*x*) + *∇f*(*x*) *T* (*y − x*)

The above lemma can be used to upper bound the regret and our proof for the main theorem is constructed by substituting the hyperplane with the Adam update rules.

The following two lemmas are used to support our main theorem. We also use some definitions sim- plify our notation, where *gt*, *∇ft*(*θt*) and *gt,i*as the *i* th element. We define *g*1: *t,i∈* R *t* as a vector that contains the *i* th dimension of the gradients over all iterations till *t*, *g*1: *t,i*= [*g₁,i,g₂,i, ··· ,gt,i*] Lemma 10.3. *Let gt*= *∇ft*(*θt*) *and g*1: *tbe defined as above and bounded, ‖gt‖*2*≤ G, ‖gt‖∞≤* *G∞. Then,* √ ∑ *T* *g* *t,i* 2 *≤* 2*G∞‖g*1: *T,i‖*2 *t*=1 *t*

*Proof.* We will prove the inequality using induction over T. √ The base case for *T* = 1, we have *g₁* 2 *,i≤* 2*G∞‖g₁,i‖*2.

For the inductive step, √ √ √ ∑ *T* *g* *t,i* 2 *T*∑*−*1 *g* *t,i* 2 *g* *T,i* 2 = + *t*=1 *t* *t*=1 *t T* √ *g* *T,i* 2 *≤* 2*G∞‖g*1: *T −*1*,i‖*2+ *T* √ √ *g²* 2 2 *T,i* = 2*G∞‖g*1: *T,i‖*2*− gT*+ *T*

2 2 *gT ,i* 4 2 2 From, *‖g*1: *T,i‖*2*− gT,i*+ 4*‖g*1: *T ,i‖*2 *≥‖g*1: *T,i‖*2*− gT,i*, we can take square root of both side and 2 have, √ *g²* 2 2 *T,i* *‖g*1: *T,i‖*2*− gT,i≤‖g*1: *T,i‖*2*−* 2*‖g*1: *T,i‖*2

*g* *T,i* 2 *≤‖g*1: *T,i‖*2*−* √ 2 *TG²∞*

√ Rearrange the inequality and substitute the *‖g*1: *T,i‖* 2 2*− gT,i* 2 term, √ √ *g²* 2 2 *T,i* *G∞‖g*1: *T,i‖*2*− gT*+ *≤* 2*G∞‖g*1: *T,i‖*2 *T*

12 12 Lemma 10.4. *Let γ*,*√ββ. For β₁, β₂ ∈* [0*,*1) *that satisfy√ββ<* 1 *and bounded gt, ‖gt‖*2*≤ G,* *‖gt‖∞≤ G∞, the following inequality holds*

∑*T* 2 *m*̂*t,i*2 1 √ *≤ √ ‖g*1: *T,i‖*2 *tv*̂*t,i*1 *− γ* 1 *− β₂* *t*=1

*√* 1*−β₂₂t*1 *Proof.* Under the assumption, *≤*. We can expand the last term in the summation (1*−β*1*t*) (1*−β*1)2 using the update rules in Algorithm 1, √ ∑*T* ∑*T* 2 *T*∑*−*1 2 *T T −k* 2 *m*̂*t,im*̂*t,i*1 *− β* ( (1 *− β₁*)*β gk,i*) 2 *k*=1 1 √ = √ + √ *T* 2 ∑*T T −j* *tv*̂*t,itv*̂*t,i*(1 *− β₁*) *t*=1 *t*=1 *Tj*=1(1 *− β*2)*β*2*g²j,i* √ *T*∑*−*1 2 *T* ∑*T T −k* 2 *m*̂*t,i*1 *− β₂₂ T*((1 *− β₁*)*β₁ gk,i*) *≤* √ + √ *T* ∑*T T −j* *tv*̂*t,i*(1 *− β₁*) *t*=1 *k*=1 *Tj*=1(1 *− β*2)*β*2*g²j,i* √ *T*∑*−*1 2 *T* ∑*T T −k* 2 *m*̂*t,i*1 *− β₂₂ T*((1 *− β₁*)*β₁ gk,i*) *≤* √ + √ *T* *tv*̂*t,i*(1 *− β₁*) *T −k* 2 *t*=1 *k*=1 *T*(1 *− β₂*)*β₂ gk,i* √ ()*T −k* *T*∑*−*1 2 *T* 2 ∑*T* 2 *m*̂*t,i*1 *− β₂₂* (1 *− β₁*) *β₁* *≤* √ + √ *T √ ‖gk,i‖*2 *T* *tv*̂*t,i*(1 *− β₁*) *T*(1 *− β₂*) *β₂* *t*=1 *k*=1 *T*∑*−*1 2∑*T* *m*̂*t,iTT −k* *≤* √ + √ *γ ‖gk,i‖*2 *tv*̂*t,iT*(1 *− β₂*) *t*=1 *k*=1

Similarly, we can upper bound the rest of the terms in the summation.

∑*T* 2∑*T T*∑*−t* *m*̂*t,i‖gt,i‖*2 *j* √ *≤* √ *tγ*

||tv̂|t(1 − β₂)||
|---|---|---|---|
||t=1|t,i t=1 T t=1|j=0 2 T j j=0|
|T|t,i 2|j|T|
|t=1|2||2 t=1|

∑ *‖g* ∑ *t,i‖* *≤* √ *tγ* *t*(1 *− β₂*)

∑ *t* 1 For *γ <* 1, using the upper bound on the arithmetic-geometric series,*ttγ <* : (1*−γ*)2

∑ *‖g ‖* ∑*T*1 ∑ *‖g* *t,i‖*2 √ *tγ ≤ √ √* *t*(1 *− β*) (1 *− γ*) 1 *− β₂ t* *j*=0

Apply Lemma 10.3,

∑*T* 2 *m*̂*t,i*2*G√∞* √ *≤ ‖g*1: *T,i‖*2 2 *tv*̂*t,i*(1 *− γ*) 1 *− β₂* *t*=1

2 12 To simplify the notation, we define *γ*,*√ββ*. Intuitively, our following theorem holds when the *−*12 learning rate *αt*is decaying at a rate of *t* and first moment running average coefficient *β₁,t*decay *−*8 exponentially with *λ*, that is typically close to 1, e.g. 1 *−* 10.

Theorem 10.5. *Assume that the function fthas bounded gradients, ‖∇ft*(*θ*)*‖*2*≤ G, ‖∇ft*(*θ*)*‖∞≤* *d* *G∞for all θ ∈ R and distance between any θtgenerated by Adam is bounded, ‖θn− θm‖*2*≤ D,*

12 *αt* *‖θm− θn‖∞≤ D∞for any m,n ∈{*1*,...,T}, and β₁, β₂ ∈* [0*,*1) *satisfy√ββ<* 1*. Let αt=√* *and β₁,t*= *β₁λ* *t−*1 *,λ ∈* (0*,*1)*. Adam achieves the following guarantee, for all T ≥* 1*.*

2 ∑ √*d*∑*d*∑*d* 2 *√* *D α*(*β₁* + 1)*G∞D∞G∞*1 *− β₂* *R*(*T*) *≤ T v*̂*T,i*+ *√* 2 *‖g*1: *T,i‖*2+ 2 2*α*(1 *− β₁*) *i*=1 (1 *− β₁*) 1 *− β₂*(1 *− γ*) *i*=1 *i*=1 2*α*(1 *− β₁*)(1 *− λ*)

*Proof.* Using Lemma 10.2, we have,

∑ *d* *f* *t* (*θt*) *− ft*(*θ* *∗* ) *≤ gtT*(*θt− θ* *∗* ) = *gt,i*(*θt,i− θ,i* *∗* ) *i*=1

From the update rules presented in algorithm 1,

√ *θ* *t*+1= *θt− αtm*̂*t/ v*̂*t* () *αtβ₁,t*(1 *− β₁,t*) = *θt−* *t* *√ mt−*1+ *√ gt* 1 *− β₁ v*̂*tv*̂*t*

We focus on the *i* th dimension of the parameter vector *θt∈ R* *d*. Subtract the scalar *θ,i* *∗* and square both sides of the above update rule, we have,

*∗* 2 *∗* 22*αtβ₁,tβ₁,t*)*∗* 2*m*̂*t,i* 2 (*θt*+1*,i− θ,i*) =(*θt,i− θ,i*) *−* *t* ( √ *mt−*1*,i*+ (1 *−* √ *gt,i*)(*θt,i− θ,i*) + *αt*( √) 1 *− β₁ v*̂*t,iv*̂*t,iv*̂*t,i*

We can rearrange the above equation and use Young’s inequality, √ *ab ≤ a²/*2 + *b²/*2. Also, it can be √ ∑ *tj t−j* 2 √ *t* shown that *v*̂*t,i*==1(1 *− β₂*)*β₂ gj,i/* 1 *− β₂ ≤‖g*1: *t,i‖*2and *β₁,t≤ β₁*. Then

*t* √ () *∗* (1 *− β₁*) *v*̂*t,i* *∗* 2 *∗* 2 *g* *t,i*(*θt,i− θ,i*) = (*θt,i− θ,t*) *−* (*θt*+1*,i− θ,i*) 2*αt*(1 *− β₁,t*)

4 1√ *β₁,tv*̂*t−*1*,i ∗√ mt−*1*,iαt*(1 *− β₁* *t* ) *v*̂*t,i m*̂*t,i* 2 + *√* (*θ,i− θt,i*) *αt−*1 1+ ( √) (1 *− β₁,t*) *αt−*1 *v*̂ 4 2(1 *− β₁,t*) *v*̂*t,i* *t−*1*,i* () 1*∗* 2 *∗* 2√ *β₁,t ∗* 2√ *≤* (*θt,i− θ,t*) *−* (*θt*+1*,i− θ,i*) *v*̂*t,i*+ (*θ,i− θt,i*) *v*̂*t−*1*,i* 2*αt*(1 *− β₁*) 2*αt−*1(1 *− β₁,t*)

*β₁αt−*1*m²t−*1*,iαtm*̂ 2 *t,i* + √ + √ 2(1 *− β₁*) *v*̂*t−*1*,i*2(1 *− β₁*) *v*̂*t,i*

We apply Lemma 10.4 to the above inequality and derive the regret bound by summing across all the dimensions for *i ∈* 1*,...,d* in the upper bound of *ft*(*θt*) *− ft*(*θ* *∗* ) and the sequence of convex functions for *t ∈* 1*,...,T*:

∑ *d* 1 √ ∑ *d*∑*T* 1 *v*̂*t,iv*̂*t−*1*,i* √ √

*R*(*T*) *≤* (*θ₁,i− θ,i* *∗* ) 2 *v*̂ 1*,i*+ (*θt,i− θ,i* *∗* ) 2 ( *−*) *i*=1 2*α₁*(1 *− β₁*) *i*=1 *t*=2 2(1 *− β₁*) *αtαt−*1

∑ *d*∑*d* *β₁αG∞αG∞* + *√ ‖g*1: *T,i‖*2+ *√ ‖g*1: *T,i‖*2 (1 *− β₁*) 1 *− β₂*(1 *− γ*) (1 *− β₁*) 1 *− β₂*(1 *− γ*)

||2 i=1 1:T,i 2|2 i=1 1:T,i 2|
|---|---|---|
|d T|||

∑ ∑ *β₁* *,t* √ + (*θ,i* *∗* *− θt,i*) 2 *v*̂ *t,i* *i*=1 *t*=1 2*αt*(1 *− β₁,t*)

*∗* From the assumption, *‖θt− θ ‖*2*≤ D*, *‖θm− θn‖∞≤ D∞*, we have:

2 ∑ √*d*∑*d* 2 ∑ ∑*d t*√ *D α*(1 + *β₁*)*G∞D∞β₁,t* *R*(*T*) *≤ T v*̂*T,i*+ *√ ‖g*1: *T,i‖*2+ *tv*̂*t,i* 2*α*(1 *− β₁*) 1 *− β₂*(1 *− γ*) 2*α,t*)

||(1 − β₁)||(1 − β₁|
|---|---|---|---|
|i=1|T,i|2 i=1 1:T,i|i=1 t=1|
|d||d||
|i=1|T,i|2 i=1 1:T,i||
||d t|||

2 ∑ √ ∑ *D α*(1 + *β₁*)*G∞* *≤ T v*̂ + *√ ‖g ‖*2 2*α*(1 *− β₁*) (1 *− β₁*) 1 *− β₂*(1 *− γ*) *√* 2 ∑ ∑ *D∞G∞*1 *− β₂ β₁,t√* + *t* 2*α* (1 *− β₁,t*) *i*=1 *t*=1

We can use arithmetic geometric series upper bound for the last term:

∑*tβ₁t* *√* ∑ 1 *√* *,t t−*1 *t ≤ λ t* (1 *− β₁,t*) (1 *− β₁*) *t*=1 *t*=1 ∑*t*1 *t−*1 *≤ λ t* (1 *− β₁*) *t*=1 1 *≤* (1 *− β₁*)(1 *− λ*)2

Therefore, we have the following regret bound:

2 ∑ √*d*∑*d*∑*d* 2*√* *D α*(1 + *β₁*)*G∞D∞G∞*1 *− β₂* *R*(*T*) *≤ T v*̂*T,i*+ *√ ‖g*1: *T,i‖*2+ 2*α*(1 *− β₁*)22*αβ₁*(1 *− λ*)2 (1 *− β₁*) 1 *− β₂*(1 *− γ*) *i*=1 *i*=1 *i*=1

Source: https://arxiv.org/pdf/1412.6980
