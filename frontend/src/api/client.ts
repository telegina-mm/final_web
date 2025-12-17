import axios from 'axios'

const api = axios.create({
  baseURL: '/api',
  headers: {
    'Content-Type': 'application/json',
  },
})

api.interceptors.request.use((config) => {
  // Простая аутентификация через заголовок X-User-Id (для лабораторной работы)
  const userStr = localStorage.getItem('user')
  if (userStr) {
    try {
      const user = JSON.parse(userStr)
      if (user.id) {
        config.headers['X-User-Id'] = user.id.toString()
      }
    } catch (e) {
      // Игнорируем ошибки парсинга
    }
  }
  return config
})

api.interceptors.response.use(
  (response) => response,
  (error) => {
    // Убираем автоматический редирект на логин при 401
    // Просто возвращаем ошибку
    return Promise.reject(error)
  }
)

export default api

