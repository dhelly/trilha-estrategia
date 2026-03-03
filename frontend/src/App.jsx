import { useState, useEffect } from 'react'
import axios from 'axios'
import ReactMarkdown from 'react-markdown'
import remarkGfm from 'remark-gfm'
import './App.css'

const API_URL = 'http://localhost:8000/api'

function App() {
  const [tasks, setTasks] = useState([])
  const [loading, setLoading] = useState(true)
  const [selectedTask, setSelectedTask] = useState(null)
  const [taskContent, setTaskContent] = useState('')
  const [contentLoading, setContentLoading] = useState(false)

  useEffect(() => {
    fetchTasks()
  }, [])

  const fetchTasks = async () => {
    try {
      const response = await axios.get(`${API_URL}/tasks`)
      setTasks(response.data)
      setLoading(false)
    } catch (error) {
      console.error('Error fetching tasks:', error)
      setLoading(false)
    }
  }

  const updateTaskStatus = async (taskId, newStatus, newHoras) => {
    try {
      const payload = {}
      if (newStatus !== undefined) payload.Status = newStatus
      if (newHoras !== undefined) payload.Horas = newHoras

      await axios.put(`${API_URL}/tasks/${taskId}`, payload)
      // Update local state optimistic
      setTasks(tasks.map(t => t.id === taskId ? { ...t, ...payload } : t))
    } catch (error) {
      console.error('Error updating task:', error)
    }
  }

  const viewTaskDescription = async (taskId) => {
    setSelectedTask(taskId)
    setContentLoading(true)
    try {
      const response = await axios.get(`${API_URL}/tasks/${taskId}/description`)
      setTaskContent(response.data.content)
    } catch (error) {
      console.error('Error fetching description:', error)
      setTaskContent('Erro ao carregar a descrição da tarefa.')
    } finally {
      setContentLoading(false)
    }
  }

  const closeModal = () => {
    setSelectedTask(null)
    setTaskContent('')
  }

  if (loading) {
    return (
      <div className="min-h-screen bg-slate-50 flex items-center justify-center">
        <div className="animate-spin rounded-full h-12 w-12 border-t-4 border-b-4 border-tcu-blue"></div>
      </div>
    )
  }

  // Count metrics
  const totalTasks = tasks.length
  const completedTasks = tasks.filter(t => t.Status === 'Concluído').length
  const progressPercentage = totalTasks > 0 ? Math.round((completedTasks / totalTasks) * 100) : 0

  return (
    <div className="min-h-screen bg-slate-50 py-8 px-4 sm:px-6 lg:px-8">
      <div className="max-w-6xl mx-auto space-y-8">

        {/* Header */}
        <header className="bg-white rounded-2xl shadow-sm border border-slate-100 p-8 flex flex-col md:flex-row items-center justify-between">
          <div className="flex items-center space-x-4">
            <div className="bg-tcu-blue p-3 rounded-xl shadow-inner">
              <svg className="w-8 h-8 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 6V4m0 2a2 2 0 100 4m0-4a2 2 0 110 4m-6 8a2 2 0 100-4m0 4a2 2 0 110-4m0 4v2m0-6V4m6 6v10m6-2a2 2 0 100-4m0 4a2 2 0 110-4m0 4v2m0-6V4" />
              </svg>
            </div>
            <div>
              <h1 className="text-2xl font-bold text-slate-800 tracking-tight">Gerenciador de Estudos Privado<span className="text-tcu-gold ml-2">TCU</span></h1>
              <p className="text-slate-500 mt-1 font-medium">Trilha Estratégica</p>
            </div>
          </div>

          <div className="mt-6 md:mt-0 flex items-center space-x-6">
            <div className="text-center">
              <p className="text-sm text-slate-500 uppercase tracking-widest font-semibold">Progresso</p>
              <p className="text-3xl font-bold text-tcu-blue">{progressPercentage}%</p>
            </div>
            <div className="w-32 h-2 bg-slate-100 rounded-full overflow-hidden">
              <div
                className="h-full bg-tcu-gold transition-all duration-1000 ease-out"
                style={{ width: `${progressPercentage}%` }}
              ></div>
            </div>
          </div>
        </header>

        {/* Task List */}
        <div className="bg-white rounded-2xl shadow-sm border border-slate-100 overflow-hidden">
          <div className="overflow-x-auto">
            <table className="min-w-full divide-y divide-slate-100">
              <thead className="bg-slate-50/50">
                <tr>
                  <th scope="col" className="px-6 py-4 text-left text-xs font-semibold text-slate-500 uppercase tracking-wider">Trilha/Matéria</th>
                  <th scope="col" className="px-6 py-4 text-left text-xs font-semibold text-slate-500 uppercase tracking-wider">Descrição Inicial</th>
                  <th scope="col" className="px-6 py-4 text-left text-xs font-semibold text-slate-500 uppercase tracking-wider">Horas</th>
                  <th scope="col" className="px-6 py-4 text-left text-xs font-semibold text-slate-500 uppercase tracking-wider">Status</th>
                  <th scope="col" className="px-6 py-4 text-left text-xs font-semibold text-slate-500 uppercase tracking-wider">Ações</th>
                </tr>
              </thead>
              <tbody className="bg-white divide-y divide-slate-50">
                {tasks.map((task) => (
                  <tr key={task.id} className="hover:bg-slate-50/50 transition-colors group">
                    <td className="px-6 py-4 whitespace-nowrap">
                      <div className="flex items-center">
                        <span className={`px-2.5 py-1 inline-flex text-xs leading-5 font-semibold rounded-md ${task.tipo === 'Teoria' ? 'bg-blue-50 text-blue-700' :
                          task.tipo === 'Revisão' ? 'bg-purple-50 text-purple-700' :
                            'bg-emerald-50 text-emerald-700'
                          }`}>
                          Aula {task.trilha}
                        </span>
                        <div className="ml-3 text-sm font-medium text-slate-900">{task.materia}</div>
                      </div>
                    </td>
                    <td className="px-6 py-4">
                      <div className="text-sm text-slate-600 line-clamp-2 max-w-xs" title={task.descricao}>
                        {task.descricao}
                      </div>
                    </td>
                    <td className="px-6 py-4 whitespace-nowrap">
                      <div className="flex items-center">
                        <button
                          onClick={() => updateTaskStatus(task.id, undefined, Math.max(0, task.Horas - 0.5))}
                          className="text-slate-400 hover:text-slate-600 px-2 font-mono text-lg transition-colors"
                        >-</button>
                        <span className="text-sm font-semibold text-slate-800 w-8 text-center">{task.Horas}h</span>
                        <button
                          onClick={() => updateTaskStatus(task.id, undefined, task.Horas + 0.5)}
                          className="text-slate-400 hover:text-slate-600 px-2 font-mono text-lg transition-colors"
                        >+</button>
                      </div>
                    </td>
                    <td className="px-6 py-4 whitespace-nowrap">
                      <select
                        value={task.Status}
                        onChange={(e) => updateTaskStatus(task.id, e.target.value, undefined)}
                        className={`text-sm font-semibold rounded-lg border-0 py-1.5 pl-3 pr-8 shadow-sm ring-1 ring-inset focus:ring-2 focus:ring-inset sm:text-sm sm:leading-6 cursor-pointer transition-shadow ${task.Status === 'Concluído' ? 'bg-emerald-50 text-emerald-700 ring-emerald-200 focus:ring-emerald-500' :
                          task.Status === 'Em Execução' ? 'bg-amber-50 text-amber-700 ring-amber-200 focus:ring-amber-500' :
                            'bg-slate-50 text-slate-700 ring-slate-200 focus:ring-slate-500'
                          }`}
                      >
                        <option value="Pendente" className="bg-white text-slate-800">Pendente</option>
                        <option value="Em Execução" className="bg-white text-slate-800">Em Execução</option>
                        <option value="Concluído" className="bg-white text-slate-800">Concluído</option>
                      </select>
                    </td>
                    <td className="px-6 py-4 whitespace-nowrap text-sm font-medium">
                      <button
                        onClick={() => viewTaskDescription(task.id)}
                        className="text-tcu-blue hover:text-tcu-gold flex items-center gap-1.5 transition-colors font-semibold"
                      >
                        <svg className="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15 12a3 3 0 11-6 0 3 3 0 016 0z" />
                          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M2.458 12C3.732 7.943 7.523 5 12 5c4.478 0 8.268 2.943 9.542 7-1.274 4.057-5.064 7-9.542 7-4.477 0-8.268-2.943-9.542-7z" />
                        </svg>
                        Detalhes
                      </button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>

        {/* Markdown Modal */}
        {selectedTask && (
          <div className="fixed inset-0 z-50 overflow-y-auto" aria-labelledby="modal-title" role="dialog" aria-modal="true">
            <div className="flex items-end justify-center min-h-screen pt-4 px-4 pb-20 text-center sm:block sm:p-0">

              <div className="fixed inset-0 bg-slate-900/60 transition-opacity backdrop-blur-sm" aria-hidden="true" onClick={closeModal}></div>

              <span className="hidden sm:inline-block sm:align-middle sm:h-screen" aria-hidden="true">&#8203;</span>

              <div className="relative z-10 inline-block align-bottom bg-white rounded-2xl text-left overflow-hidden shadow-2xl transform transition-all sm:my-8 sm:align-middle sm:max-w-2xl w-full border border-slate-100">
                <div className="bg-white px-4 pt-5 pb-4 sm:p-6 sm:pb-4">
                  <div className="sm:flex sm:items-start">
                    <div className="mt-3 text-center sm:mt-0 sm:ml-4 sm:text-left w-full">
                      <div className="flex justify-between items-center border-b border-slate-100 pb-4 mb-4">
                        <h3 className="text-xl leading-6 font-bold text-slate-800" id="modal-title">
                          Detalhes da Tarefa #{selectedTask}
                        </h3>
                        <button onClick={closeModal} className="text-slate-400 hover:text-slate-600 transition-colors p-1 rounded-full hover:bg-slate-50">
                          <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
                          </svg>
                        </button>
                      </div>

                      <div className="mt-2 text-slate-600 text-sm overflow-y-auto max-h-[60vh] pr-2 custom-scrollbar">
                        {contentLoading ? (
                          <div className="flex justify-center items-center py-12">
                            <div className="animate-spin rounded-full h-8 w-8 border-t-2 border-b-2 border-tcu-blue"></div>
                          </div>
                        ) : (
                          <article className="prose prose-slate prose-sm sm:prose-base max-w-none">
                            <ReactMarkdown
                              remarkPlugins={[remarkGfm]}
                              components={{
                                a: ({ node, ...props }) => <a {...props} target="_blank" rel="noopener noreferrer" />
                              }}
                            >
                              {taskContent}
                            </ReactMarkdown>
                          </article>
                        )}
                      </div>
                    </div>
                  </div>
                </div>
                <div className="bg-slate-50 px-4 py-3 sm:px-6 sm:flex sm:flex-row-reverse border-t border-slate-100">
                  <button
                    type="button"
                    className="w-full inline-flex justify-center rounded-xl border border-transparent shadow-sm px-6 py-2.5 bg-tcu-blue text-base font-medium text-white hover:bg-[#08315c] focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-tcu-blue sm:ml-3 sm:w-auto sm:text-sm transition-colors"
                    onClick={closeModal}
                  >
                    Fechar
                  </button>
                </div>
              </div>
            </div>
          </div>
        )}

      </div>
    </div>
  )
}

export default App
