import { useState } from 'react'
import { useQuery } from '@tanstack/react-query'
import { Link, useNavigate } from 'react-router-dom'
import { postsApi, Post } from '../api/posts'
import { usersApi, User } from '../api/users'
import './Search.css'

export default function Search() {
  const [query, setQuery] = useState('')
  const [searchType, setSearchType] = useState<'posts' | 'users'>('posts')
  const [searchQuery, setSearchQuery] = useState('')

  const { data: posts, isLoading: postsLoading } = useQuery({
    queryKey: ['search-posts', searchQuery],
    queryFn: () => postsApi.search(searchQuery),
    enabled: searchType === 'posts' && searchQuery.length > 0,
  })

  const { data: users, isLoading: usersLoading } = useQuery({
    queryKey: ['search-users', searchQuery],
    queryFn: () => usersApi.getAll({ search: searchQuery }),
    enabled: searchType === 'users' && searchQuery.length > 0,
  })

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault()
    if (query.trim()) {
      setSearchQuery(query.trim())
    }
  }

  return (
    <div className="search">
      <h1>Поиск</h1>
      <form onSubmit={handleSubmit} className="search-form">
        <input
          type="text"
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          placeholder="Введите запрос..."
          className="search-input"
        />
        <div className="search-type">
          <label>
            <input
              type="radio"
              value="posts"
              checked={searchType === 'posts'}
              onChange={(e) => setSearchType(e.target.value as 'posts' | 'users')}
            />
            Посты
          </label>
          <label>
            <input
              type="radio"
              value="users"
              checked={searchType === 'users'}
              onChange={(e) => setSearchType(e.target.value as 'posts' | 'users')}
            />
            Пользователи
          </label>
        </div>
        <button type="submit" className="btn btn-primary">
          Найти
        </button>
      </form>

      {searchQuery && (
        <div className="search-results">
          {searchType === 'posts' ? (
            <>
              {postsLoading ? (
                <div>Загрузка...</div>
              ) : posts && posts.length > 0 ? (
                <div className="posts-list">
                  {posts.map((post) => (
                    <PostCard key={post.id} post={post} />
                  ))}
                </div>
              ) : (
                <p>Посты не найдены</p>
              )}
            </>
          ) : (
            <>
              {usersLoading ? (
                <div>Загрузка...</div>
              ) : users && users.length > 0 ? (
                <div className="users-list">
                  {users.map((user) => (
                    <UserCard key={user.id} user={user} />
                  ))}
                </div>
              ) : (
                <p>Пользователи не найдены</p>
              )}
            </>
          )}
        </div>
      )}
    </div>
  )
}

function PostCard({ post }: { post: Post }) {
  return (
    <article className="post-card">
      <Link to={`/post/${post.id}`}>
        <h2>{post.title}</h2>
      </Link>
      <p className="post-meta">
        Автор: {post.authorId} | {new Date(post.createdAt).toLocaleDateString('ru-RU')}
      </p>
      <p className="post-excerpt">{post.content.substring(0, 200)}...</p>
    </article>
  )
}

function UserCard({ user }: { user: User }) {
  return (
    <div className="user-card">
      <h3>{user.username}</h3>
      <p>{user.email}</p>
      <p>Роль: {user.role}</p>
    </div>
  )
}

