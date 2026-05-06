import { apiClient } from './apiClient'

export async function askQuestion({ documentId, question, history }) {
  const res = await apiClient.post('/api/chat', {
    document_id: documentId,
    question,
    history,
  })
  return res.data
}
