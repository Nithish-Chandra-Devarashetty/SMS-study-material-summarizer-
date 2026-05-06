import { useEffect, useMemo, useState } from 'react'

const STORAGE_KEY = 'sma_state_v1'

export function useAppStore() {
  const [state, setState] = useState(() => {
    try {
      const raw = localStorage.getItem(STORAGE_KEY)
      return raw ? JSON.parse(raw) : { document: null, chat: [] }
    } catch {
      return { document: null, chat: [] }
    }
  })

  useEffect(() => {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(state))
    } catch {
      // ignore
    }
  }, [state])

  const actions = useMemo(() => {
    return {
      setDocument(doc) {
        setState((s) => ({ ...s, document: doc, chat: [] }))
      },
      appendChat(message) {
        setState((s) => ({ ...s, chat: [...s.chat, message] }))
      },
      clearChat() {
        setState((s) => ({ ...s, chat: [] }))
      },
    }
  }, [])

  return [state, actions]
}
