import { useState } from 'react'
import { useQuery } from '@tanstack/react-query'
import { Link } from 'react-router-dom'
import { postsApi, Post } from '../api/posts'
import './Home.css'

export default function Home() {
  const [page, setPage] = useState(1)
  const limit = 10

  const { data: posts, isLoading, error } = useQuery({
    queryKey: ['posts', page],
    queryFn: () => postsApi.getAll({ skip: (page - 1) * limit, limit }),
  })

  if (isLoading) return <div>Загрузка...</div>
  if (error) return <div>Ошибка загрузки постов</div>

  return (
    <div className="home">
      <h1>Последние посты</h1>
      {posts && posts.length === 0 ? (
        <p>Пока нет постов</p>
      ) : (
        <div className="posts-list">
          {posts?.map((post) => (
            <PostCard key={post.id} post={post} />
          ))}
        </div>
      )}
      <div className="pagination">
        <button
          onClick={() => setPage((p) => Math.max(1, p - 1))}
          disabled={page === 1}
          className="btn btn-secondary"
        >
          Назад
        </button>
        <span>Страница {page}</span>
        <button
          onClick={() => setPage((p) => p + 1)}
          disabled={posts && posts.length < limit}
          className="btn btn-secondary"
        >
          Вперед
        </button>
      </div>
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
        Автор: {post.authorId} | {new Date(post.createdAt).toLocaleDateString('ru-RU')} |
        Рейтинг: {post.averageRating?.toFixed(1) || 'Нет'} ({post.ratingCount}) |
        Комментарии: {post.commentCount} | Избранное: {post.favoriteCount}
      </p>
      <p className="post-excerpt">{post.content.substring(0, 200)}...</p>
    </article>
  )
}

