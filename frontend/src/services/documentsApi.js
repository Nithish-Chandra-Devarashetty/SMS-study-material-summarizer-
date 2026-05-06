import { apiClient } from './apiClient'

export async function uploadDocument(file) {
  const form = new FormData()
  form.append('file', file)
  const res = await apiClient.post('/api/documents/upload', form, {
    headers: { 'Content-Type': 'multipart/form-data' },
  })
  return res.data
}
