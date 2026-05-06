import React, { useCallback } from 'react'

export default function FileDropzone({ onFile, accept }) {
  const onChange = useCallback(
    (e) => {
      const f = e.target.files?.[0]
      if (f) onFile(f)
    },
    [onFile]
  )

  return (
    <div className="rounded-2xl border-2 border-dashed border-slate-300 bg-slate-50 p-6">
      <div className="flex flex-col items-center text-center">
        <div className="text-sm font-medium text-slate-800">Drop a file or browse</div>
        <div className="mt-1 text-xs text-slate-500">PDF, DOCX, PPTX</div>
        <input
          className="mt-4 block w-full cursor-pointer rounded-lg border border-slate-200 bg-white px-3 py-2 text-sm"
          type="file"
          accept={accept}
          onChange={onChange}
        />
      </div>
    </div>
  )
}
