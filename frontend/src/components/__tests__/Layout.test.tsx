import { describe, it, expect } from 'vitest'
import { render, screen } from '@testing-library/react'
import { BrowserRouter } from 'react-router-dom'
import Layout from '../Layout'
import { AuthProvider } from '../../contexts/AuthContext'

describe('Layout', () => {
  it('renders header and footer', () => {
    render(
      <BrowserRouter>
        <AuthProvider>
          <Layout>
            <div>Test content</div>
          </Layout>
        </AuthProvider>
      </BrowserRouter>
    )

    expect(screen.getByText('Blog Platform')).toBeInTheDocument()
    expect(screen.getByText('Test content')).toBeInTheDocument()
  })
})

