import { useState } from 'react'
import { useQuery } from '@tanstack/react-query'
import { adminApi, AdminUser, AdminPost, AdminComment, AdminRating, AdminFavorite, AdminStats } from '../api/admin'
import './Admin.css'

type TabType = 'users' | 'posts' | 'comments' | 'ratings' | 'favorites' | 'stats'

export default function Admin() {
  const [activeTab, setActiveTab] = useState<TabType>('users')

  // Всегда загружаем данные для активной вкладки
  const shouldLoadUsers = activeTab === 'users'
  const shouldLoadPosts = activeTab === 'posts'
  const shouldLoadComments = activeTab === 'comments'
  const shouldLoadRatings = activeTab === 'ratings'
  const shouldLoadFavorites = activeTab === 'favorites'
  const shouldLoadStats = activeTab === 'stats'

  const { data: users, isLoading: usersLoading, error: usersError } = useQuery({
    queryKey: ['admin', 'users'],
    queryFn: adminApi.getUsers,
    enabled: shouldLoadUsers,
  })

  const { data: posts, isLoading: postsLoading, error: postsError } = useQuery({
    queryKey: ['admin', 'posts'],
    queryFn: adminApi.getPosts,
    enabled: shouldLoadPosts,
  })

  const { data: comments, isLoading: commentsLoading, error: commentsError } = useQuery({
    queryKey: ['admin', 'comments'],
    queryFn: adminApi.getComments,
    enabled: shouldLoadComments,
  })

  const { data: ratings, isLoading: ratingsLoading, error: ratingsError } = useQuery({
    queryKey: ['admin', 'ratings'],
    queryFn: adminApi.getRatings,
    enabled: shouldLoadRatings,
  })

  const { data: favorites, isLoading: favoritesLoading, error: favoritesError } = useQuery({
    queryKey: ['admin', 'favorites'],
    queryFn: adminApi.getFavorites,
    enabled: shouldLoadFavorites,
  })

  const { data: stats, isLoading: statsLoading, error: statsError } = useQuery({
    queryKey: ['admin', 'stats'],
    queryFn: adminApi.getStats,
    enabled: shouldLoadStats,
  })

  const isLoading =
    (activeTab === 'users' && usersLoading) ||
    (activeTab === 'posts' && postsLoading) ||
    (activeTab === 'comments' && commentsLoading) ||
    (activeTab === 'ratings' && ratingsLoading) ||
    (activeTab === 'favorites' && favoritesLoading) ||
    (activeTab === 'stats' && statsLoading)

  const currentError =
    (activeTab === 'users' && usersError) ||
    (activeTab === 'posts' && postsError) ||
    (activeTab === 'comments' && commentsError) ||
    (activeTab === 'ratings' && ratingsError) ||
    (activeTab === 'favorites' && favoritesError) ||
    (activeTab === 'stats' && statsError) ||
    null

  // Отладочная информация
  console.log('Admin component rendered', { activeTab, users, isLoading, currentError })

  return (
    <div className="admin-page" style={{ minHeight: '400px' }}>
      <h1>Админ-панель: Просмотр базы данных</h1>
      <p style={{ marginBottom: '20px', color: '#666' }}>
        Просмотр всех данных из базы данных, включая пароли пользователей
      </p>
      
      {/* Отладочная информация */}
      {process.env.NODE_ENV === 'development' && (
        <div style={{ padding: '10px', background: '#f0f0f0', marginBottom: '20px', fontSize: '12px' }}>
          Debug: activeTab={activeTab}, users={users?.length || 0}, isLoading={isLoading ? 'true' : 'false'}, error={currentError ? 'yes' : 'no'}
        </div>
      )}

      <div className="admin-tabs">
        <button
          className={activeTab === 'users' ? 'active' : ''}
          onClick={() => setActiveTab('users')}
        >
          Пользователи ({users?.length || 0})
        </button>
        <button
          className={activeTab === 'posts' ? 'active' : ''}
          onClick={() => setActiveTab('posts')}
        >
          Посты ({posts?.length || 0})
        </button>
        <button
          className={activeTab === 'comments' ? 'active' : ''}
          onClick={() => setActiveTab('comments')}
        >
          Комментарии ({comments?.length || 0})
        </button>
        <button
          className={activeTab === 'ratings' ? 'active' : ''}
          onClick={() => setActiveTab('ratings')}
        >
          Оценки ({ratings?.length || 0})
        </button>
        <button
          className={activeTab === 'favorites' ? 'active' : ''}
          onClick={() => setActiveTab('favorites')}
        >
          Избранное ({favorites?.length || 0})
        </button>
        <button
          className={activeTab === 'stats' ? 'active' : ''}
          onClick={() => setActiveTab('stats')}
        >
          Статистика
        </button>
      </div>

      <div className="admin-content">
        {isLoading && <div className="loading">Загрузка...</div>}

        {currentError && (
          <div className="error">
            Ошибка загрузки: {currentError instanceof Error ? currentError.message : 'Неизвестная ошибка'}
            <br />
            Проверьте консоль браузера (F12) для подробностей
          </div>
        )}

        {!isLoading && !currentError && activeTab === 'users' && !users && (
          <div className="empty-state">Нет данных</div>
        )}

        {activeTab === 'users' && users && users.length > 0 && (
          <div className="table-container">
            <table className="admin-table">
              <thead>
                <tr>
                  <th>ID</th>
                  <th>Имя пользователя</th>
                  <th>Email</th>
                  <th>Пароль</th>
                  <th>Роль</th>
                  <th>Создан</th>
                </tr>
              </thead>
              <tbody>
                {users.map((user) => (
                  <tr key={user.id}>
                    <td>{user.id}</td>
                    <td>{user.username}</td>
                    <td>{user.email}</td>
                    <td className="password-cell">{user.password}</td>
                    <td>{user.role}</td>
                    <td>{user.created_at ? new Date(user.created_at).toLocaleString('ru-RU') : '-'}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}

        {activeTab === 'users' && users && users.length === 0 && (
          <div className="empty-state">Нет пользователей в базе данных</div>
        )}

        {activeTab === 'posts' && posts && (
          <div className="table-container">
            <table className="admin-table">
              <thead>
                <tr>
                  <th>ID</th>
                  <th>Автор ID</th>
                  <th>Заголовок</th>
                  <th>Содержание</th>
                  <th>Создан</th>
                </tr>
              </thead>
              <tbody>
                {posts.map((post) => (
                  <tr key={post.id}>
                    <td>{post.id}</td>
                    <td>{post.author_id}</td>
                    <td>{post.title}</td>
                    <td className="content-cell">{post.content}</td>
                    <td>{post.created_at ? new Date(post.created_at).toLocaleString('ru-RU') : '-'}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}

        {activeTab === 'comments' && comments && (
          <div className="table-container">
            <table className="admin-table">
              <thead>
                <tr>
                  <th>ID</th>
                  <th>Пост ID</th>
                  <th>Автор ID</th>
                  <th>Содержание</th>
                  <th>Создан</th>
                </tr>
              </thead>
              <tbody>
                {comments.map((comment) => (
                  <tr key={comment.id}>
                    <td>{comment.id}</td>
                    <td>{comment.post_id}</td>
                    <td>{comment.author_id}</td>
                    <td className="content-cell">{comment.content}</td>
                    <td>{comment.created_at ? new Date(comment.created_at).toLocaleString('ru-RU') : '-'}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}

        {activeTab === 'ratings' && ratings && (
          <div className="table-container">
            <table className="admin-table">
              <thead>
                <tr>
                  <th>ID</th>
                  <th>Пользователь ID</th>
                  <th>Пост ID</th>
                  <th>Оценка</th>
                  <th>Создан</th>
                </tr>
              </thead>
              <tbody>
                {ratings.map((rating) => (
                  <tr key={rating.id}>
                    <td>{rating.id}</td>
                    <td>{rating.user_id}</td>
                    <td>{rating.post_id}</td>
                    <td>{rating.value}</td>
                    <td>{rating.created_at ? new Date(rating.created_at).toLocaleString('ru-RU') : '-'}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}

        {activeTab === 'favorites' && favorites && (
          <div className="table-container">
            <table className="admin-table">
              <thead>
                <tr>
                  <th>ID</th>
                  <th>Пользователь ID</th>
                  <th>Пост ID</th>
                  <th>Создан</th>
                </tr>
              </thead>
              <tbody>
                {favorites.map((favorite) => (
                  <tr key={favorite.id}>
                    <td>{favorite.id}</td>
                    <td>{favorite.user_id}</td>
                    <td>{favorite.post_id}</td>
                    <td>{favorite.created_at ? new Date(favorite.created_at).toLocaleString('ru-RU') : '-'}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}

        {activeTab === 'stats' && stats && (
          <div className="stats-container">
            <div className="stat-card">
              <h3>Пользователи</h3>
              <p className="stat-number">{stats.users}</p>
            </div>
            <div className="stat-card">
              <h3>Посты</h3>
              <p className="stat-number">{stats.posts}</p>
            </div>
            <div className="stat-card">
              <h3>Комментарии</h3>
              <p className="stat-number">{stats.comments}</p>
            </div>
            <div className="stat-card">
              <h3>Оценки</h3>
              <p className="stat-number">{stats.ratings}</p>
            </div>
            <div className="stat-card">
              <h3>Избранное</h3>
              <p className="stat-number">{stats.favorites}</p>
            </div>
          </div>
        )}
      </div>
    </div>
  )
}

