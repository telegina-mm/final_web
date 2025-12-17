import { useState, useEffect } from 'react'
import { useParams, useNavigate, Link } from 'react-router-dom'
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { postsApi } from '../api/posts'
import { commentsApi, Comment } from '../api/comments'
import { ratingsApi } from '../api/ratings'
import { favoritesApi } from '../api/favorites'
import { useAuth } from '../contexts/AuthContext'
import './PostDetail.css'

export default function PostDetail() {
  const { id } = useParams<{ id: string }>()
  const { user } = useAuth()
  const navigate = useNavigate()
  const queryClient = useQueryClient()
  const [commentText, setCommentText] = useState('')
  const [rating, setRating] = useState(0)
  const [isFavorite, setIsFavorite] = useState(false)

  const { data: post, isLoading } = useQuery({
    queryKey: ['post', id],
    queryFn: () => postsApi.getById(Number(id)),
    enabled: !!id,
  })

  const { data: comments } = useQuery({
    queryKey: ['comments', id],
    queryFn: () => commentsApi.getByPost(Number(id)),
    enabled: !!id,
  })

  useEffect(() => {
    if (user && id) {
      favoritesApi.check(Number(id)).then((res) => setIsFavorite(res.isFavorite))
    }
  }, [user, id])

  const createCommentMutation = useMutation({
    mutationFn: commentsApi.create,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['comments', id] })
      queryClient.invalidateQueries({ queryKey: ['post', id] })
      setCommentText('')
    },
  })

  const ratingMutation = useMutation({
    mutationFn: ratingsApi.create,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['post', id] })
    },
  })

  const favoriteMutation = useMutation({
    mutationFn: (postId: number) =>
      isFavorite ? favoritesApi.remove(postId) : favoritesApi.add(postId),
    onSuccess: () => {
      setIsFavorite(!isFavorite)
      queryClient.invalidateQueries({ queryKey: ['post', id] })
    },
  })

  const deletePostMutation = useMutation({
    mutationFn: postsApi.delete,
    onSuccess: () => {
      navigate('/')
    },
  })

  if (isLoading) return <div>Загрузка...</div>
  if (!post) return <div>Пост не найден</div>

  const handleCommentSubmit = (e: React.FormEvent) => {
    e.preventDefault()
    if (!user) {
      navigate('/login')
      return
    }
    if (commentText.trim()) {
      createCommentMutation.mutate({
        content: commentText,
        postId: post.id,
      })
    }
  }

  const handleRating = (value: number) => {
    if (!user) {
      navigate('/login')
      return
    }
    setRating(value)
    ratingMutation.mutate({ postId: post.id, value })
  }

  const handleFavorite = () => {
    if (!user) {
      navigate('/login')
      return
    }
    favoriteMutation.mutate(post.id)
  }

  const handleDelete = () => {
    if (window.confirm('Вы уверены, что хотите удалить этот пост?')) {
      deletePostMutation.mutate(post.id)
    }
  }

  return (
    <div className="post-detail">
      <article className="post">
        <h1>{post.title}</h1>
        <div className="post-meta">
          <span>Автор: {post.authorId}</span>
          <span>{new Date(post.createdAt).toLocaleDateString('ru-RU')}</span>
          {post.averageRating && (
            <span>Рейтинг: {post.averageRating.toFixed(1)} ({post.ratingCount})</span>
          )}
        </div>
        {user && user.id === post.authorId && (
          <div className="post-actions">
            <button onClick={handleDelete} className="btn btn-danger">
              Удалить
            </button>
          </div>
        )}
        <div className="post-content">{post.content}</div>
        {user && (
          <div className="post-interactions">
            <div className="rating-section">
              <span>Оцените пост: </span>
              {[1, 2, 3, 4, 5].map((value) => (
                <button
                  key={value}
                  onClick={() => handleRating(value)}
                  className={`star ${rating >= value ? 'active' : ''}`}
                >
                  ★
                </button>
              ))}
            </div>
            <button
              onClick={handleFavorite}
              className={`btn ${isFavorite ? 'btn-primary' : 'btn-secondary'}`}
            >
              {isFavorite ? '★ В избранном' : '☆ Добавить в избранное'}
            </button>
          </div>
        )}
      </article>

      <section className="comments">
        <h2>Комментарии ({comments?.length || 0})</h2>
        {user ? (
          <form onSubmit={handleCommentSubmit} className="comment-form">
            <textarea
              value={commentText}
              onChange={(e) => setCommentText(e.target.value)}
              placeholder="Напишите комментарий..."
              required
            />
            <button type="submit" className="btn btn-primary">
              Отправить
            </button>
          </form>
        ) : (
          <p>
            <Link to="/login">Войдите</Link>, чтобы оставить комментарий
          </p>
        )}
        <div className="comments-list">
          {comments?.map((comment) => (
            <CommentItem key={comment.id} comment={comment} />
          ))}
        </div>
      </section>
    </div>
  )
}

function CommentItem({ comment }: { comment: Comment }) {
  const { user } = useAuth()
  const queryClient = useQueryClient()
  const deleteMutation = useMutation({
    mutationFn: commentsApi.delete,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['comments'] })
    },
  })

  const handleDelete = () => {
    if (window.confirm('Удалить комментарий?')) {
      deleteMutation.mutate(comment.id)
    }
  }

  return (
    <div className="comment">
      <div className="comment-header">
        <span>Автор: {comment.authorId}</span>
        <span>{new Date(comment.createdAt).toLocaleDateString('ru-RU')}</span>
        {user && (user.id === comment.authorId || user.role === 'admin') && (
          <button onClick={handleDelete} className="btn btn-danger btn-sm">
            Удалить
          </button>
        )}
      </div>
      <div className="comment-content">{comment.content}</div>
    </div>
  )
}

