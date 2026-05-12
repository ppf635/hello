import numpy as np
import matplotlib.pyplot as plt

plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示问题
class KMeans:
    def __init__(self, n_clusters=3, max_iters=100, random_state=42):
        self.n_clusters = n_clusters
        self.max_iters = max_iters
        self.random_state = random_state
        self.centroids = None
        self.labels = None
    
    def fit(self, X):
        np.random.seed(self.random_state)
        n_samples = X.shape[0]
        
        # 初始化：随机选择K个点作为中心
        indices = np.random.choice(n_samples, self.n_clusters, replace=False)
        self.centroids = X[indices].copy()
        
        for _ in range(self.max_iters):
            # 分配步骤：计算每个点到所有中心的距离
            distances = np.zeros((n_samples, self.n_clusters))
            for k in range(self.n_clusters):
                distances[:, k] = np.sqrt(np.sum((X - self.centroids[k]) ** 2, axis=1))
            
            new_labels = np.argmin(distances, axis=1)
            
            # 更新步骤：计算新的中心
            new_centroids = np.zeros_like(self.centroids)
            for k in range(self.n_clusters):
                if np.sum(new_labels == k) > 0:
                    new_centroids[k] = X[new_labels == k].mean(axis=0)
                else:
                    new_centroids[k] = self.centroids[k]  # 空簇保持原中心
            
            # 检查收敛
            if np.allclose(self.centroids, new_centroids):
                self.labels = new_labels
                break
            
            self.centroids = new_centroids
            self.labels = new_labels
        
        return self
    
    def predict(self, X):
        n_samples = X.shape[0]
        distances = np.zeros((n_samples, self.n_clusters))
        for k in range(self.n_clusters):
            distances[:, k] = np.sqrt(np.sum((X - self.centroids[k]) ** 2, axis=1))
        return np.argmin(distances, axis=1)

# 生成模拟数据（不依赖sklearn）
def generate_cluster_data(n_samples=300, n_features=2, n_clusters=3, random_state=42):
    """生成模拟的聚类数据"""
    np.random.seed(random_state)
    
    # 随机生成中心点
    center_points = np.random.randn(n_clusters, n_features) * 5
    
    X_list = []
    y_list = []
    samples_per_cluster = n_samples // n_clusters
    
    for i, center in enumerate(center_points):
        # 每个簇围绕中心生成正态分布数据
        cluster_data = np.random.randn(samples_per_cluster, n_features) * 0.8 + center
        X_list.append(cluster_data)
        y_list.extend([i] * samples_per_cluster)
    
    X = np.vstack(X_list)
    y = np.array(y_list)
    
    # 打乱数据
    indices = np.random.permutation(n_samples)
    return X[indices], y[indices]

# 评估聚类效果
def evaluate_clustering(X, labels, centroids):
    """计算聚类评估指标"""
    n_samples = X.shape[0]
    n_clusters = len(centroids)
    
    # 1. 惯性（簇内平方和）
    inertia = 0
    for i in range(n_samples):
        inertia += np.sum((X[i] - centroids[labels[i]]) ** 2)
    
    # 2. 简化轮廓系数
    silhouette_scores = []
    for i in range(n_samples):
        # 到同簇其他点的平均距离
        same_cluster = X[labels == labels[i]]
        if len(same_cluster) > 1:
            a = np.mean([np.sqrt(np.sum((X[i] - p) ** 2)) for p in same_cluster if not np.array_equal(p, X[i])])
        else:
            a = 0
        
        # 到最近其他簇的平均距离
        b = np.inf
        for k in range(n_clusters):
            if k != labels[i]:
                other_cluster = X[labels == k]
                if len(other_cluster) > 0:
                    dist = np.mean([np.sqrt(np.sum((X[i] - p) ** 2)) for p in other_cluster])
                    b = min(b, dist)
        
        if max(a, b) > 0:
            s = (b - a) / max(a, b)
        else:
            s = 0
        silhouette_scores.append(s)
    
    avg_silhouette = np.mean(silhouette_scores)
    return inertia, avg_silhouette

# 肘部法则
def elbow_method(X, max_k=10):
    """肘部法则：选择最优K值"""
    inertias = []
    K_range = range(1, max_k + 1)
    
    print("计算不同K值的惯性...")
    for k in K_range:
        kmeans = KMeans(n_clusters=k, max_iters=100, random_state=42)
        kmeans.fit(X)
        
        # 计算惯性
        distances = np.zeros((X.shape[0], k))
        for i in range(k):
            distances[:, i] = np.sqrt(np.sum((X - kmeans.centroids[i]) ** 2, axis=1))
        inertia = np.sum(np.min(distances, axis=1) ** 2)
        inertias.append(inertia)
        print(f"  K={k}: 惯性={inertia:.2f}")
    
    # 绘图
    plt.figure(figsize=(10, 5))
    plt.plot(K_range, inertias, 'bo-', linewidth=2, markersize=8)
    plt.xlabel('K值（簇的数量）')
    plt.ylabel('惯性（簇内平方和）')
    plt.title('肘部法则选择最优K值')
    plt.grid(True, alpha=0.3)
    plt.xticks(K_range)
    plt.show()
    
    # 找出肘部点
    if len(inertias) > 2:
        diffs = np.diff(inertias)
        diffs2 = np.diff(diffs)
        optimal_k = np.argmax(diffs2) + 2
        print(f"\n建议的最优K值: {optimal_k}")
        return optimal_k
    return 3

# ========== 主程序 ==========
if __name__ == "__main__":
    
    # 1. 生成数据
    print("="*60)
    print("步骤1：生成模拟数据")
    print("="*60)
    X, y_true = generate_cluster_data(n_samples=300, n_features=2, n_clusters=3)
    print(f"数据形状: {X.shape}")
    print(f"真实簇数: {len(np.unique(y_true))}")
    
    # 2. 训练K-Means
    print("\n" + "="*60)
    print("步骤2：训练K-Means模型")
    print("="*60)
    kmeans = KMeans(n_clusters=3, max_iters=100, random_state=42)
    kmeans.fit(X)
    print(f"模型训练完成，实际迭代次数: {kmeans.max_iters}")
    
    # 3. 评估
    print("\n" + "="*60)
    print("步骤3：聚类评估")
    print("="*60)
    inertia, silhouette = evaluate_clustering(X, kmeans.labels, kmeans.centroids)
    print(f"惯性（簇内平方和）: {inertia:.2f}")
    print(f"平均轮廓系数: {silhouette:.3f} (范围-1~1，越接近1越好)")
    
    # 4. 可视化
    print("\n" + "="*60)
    print("步骤4：可视化结果")
    print("="*60)
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    
    # 真实标签
    axes[0].scatter(X[:, 0], X[:, 1], c=y_true, cmap='viridis', s=30)
    axes[0].set_title('真实标签')
    axes[0].set_xlabel('特征1')
    axes[0].set_ylabel('特征2')
    
    # K-Means结果
    axes[1].scatter(X[:, 0], X[:, 1], c=kmeans.labels, cmap='viridis', s=30)
    axes[1].scatter(kmeans.centroids[:, 0], kmeans.centroids[:, 1], 
                    c='red', marker='X', s=200, linewidths=3, edgecolors='black')
    axes[1].set_title(f'K-Means聚类结果 (K={kmeans.n_clusters})')
    axes[1].set_xlabel('特征1')
    axes[1].set_ylabel('特征2')
    
    plt.tight_layout()
    plt.show()
    
    # 5. 肘部法则
    print("\n" + "="*60)
    print("步骤5：肘部法则选择最优K值")
    print("="*60)
    optimal_k = elbow_method(X, max_k=8)
    
    # 6. 客户分群应用
    print("\n" + "="*60)
    print("步骤6：客户分群应用")
    print("="*60)
    
    # 生成客户数据
    np.random.seed(42)
    n_customers = 200
    
    # 特征：年收入(万)、消费评分(1-100)
    incomes = np.random.normal(6, 2.5, n_customers)
    incomes = np.clip(incomes, 1.5, 15)
    
    scores = np.random.normal(50, 25, n_customers)
    scores = np.clip(scores, 1, 100)
    
    # 手动创建有意义的客户群体
    mask1 = (incomes > 8) & (scores > 70)
    scores[mask1] = np.random.normal(85, 8, np.sum(mask1))
    mask2 = (incomes < 4) & (scores < 40)
    scores[mask2] = np.random.normal(25, 10, np.sum(mask2))
    
    X_customers = np.column_stack([incomes, scores])
    
    # 标准化
    mean = X_customers.mean(axis=0)
    std = X_customers.std(axis=0)
    X_scaled = (X_customers - mean) / std
    
    # 客户分群
    kmeans_cust = KMeans(n_clusters=4, max_iters=100, random_state=42)
    kmeans_cust.fit(X_scaled)
    labels_cust = kmeans_cust.labels
    
    # 分析客户群
    print("\n客户群特征分析:")
    print("-" * 50)
    
    for cluster_id in range(4):
        mask = labels_cust == cluster_id
        cluster_data = X_customers[mask]
        
        avg_income = cluster_data[:, 0].mean()
        avg_score = cluster_data[:, 1].mean()
        size = len(cluster_data)
        
        # 定义客户类型
        if avg_income > 8 and avg_score > 70:
            category = "🔴 高价值VIP客户"
            strategy = "贵宾服务、会员积分、新品优先"
        elif avg_income > 8 and avg_score < 50:
            category = "🟡 潜力客户"
            strategy = "优惠券刺激、体验活动、个性化推荐"
        elif avg_income < 4 and avg_score > 60:
            category = "🟠 风险客户"
            strategy = "账单提醒、分期服务、消费引导"
        elif avg_income < 4:
            category = "🔵 保守客户"
            strategy = "基础营销、节日促销"
        else:
            category = "🟢 普通客户"
            strategy = "满减活动、组合套餐"
        
        print(f"\n客户群 {cluster_id}:")
        print(f"  规模: {size}人 ({size/n_customers*100:.1f}%)")
        print(f"  平均年收入: {avg_income:.2f}万")
        print(f"  平均消费评分: {avg_score:.1f}")
        print(f"  类型: {category}")
        print(f"  策略: {strategy}")
    
    # 可视化客户分群
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    
    ax1 = axes[0]
    scatter = ax1.scatter(X_customers[:, 0], X_customers[:, 1], 
                          c=labels_cust, cmap='viridis', s=40, alpha=0.7)
    ax1.scatter(kmeans_cust.centroids[:, 0] * std[0] + mean[0], 
                kmeans_cust.centroids[:, 1] * std[1] + mean[1],
                c='red', marker='X', s=200, linewidths=3, edgecolors='black')
    ax1.set_xlabel('年收入（万）')
    ax1.set_ylabel('消费评分')
    ax1.set_title('客户分群结果')
    plt.colorbar(scatter, ax=ax1)
    
    ax2 = axes[1]
    cluster_sizes = [np.sum(labels_cust == i) for i in range(4)]
    colors = ['#ff6b6b', '#4ecdc4', '#45b7d1', '#96ceb4']
    ax2.pie(cluster_sizes, labels=[f'客户群{i}' for i in range(4)], 
            autopct='%1.1f%%', colors=colors)
    ax2.set_title('客户群规模分布')
    
    plt.suptitle('商场客户K-Means聚类分析', fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.show()
    
    print("\n" + "="*60)
    print("分析完成！")
    print("="*60)