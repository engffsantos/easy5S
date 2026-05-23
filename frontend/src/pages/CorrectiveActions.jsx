import React, { useEffect, useState } from 'react';
import Button from '../components/common/Button';
import api from '../services/api';

const CorrectiveActions = () => {
  const [user, setUser] = useState(null);
  const [actions, setActions] = useState([]);
  const [error, setError] = useState('');

  const fetchActions = async () => {
    try {
      const response = await api.get('/actions/');
      setActions(response.data);
    } catch (err) {
      setError('Erro ao buscar ações corretivas.');
    }
  };

  useEffect(() => {
    const currentUser = JSON.parse(localStorage.getItem('user'));
    setUser(currentUser);
    fetchActions();
  }, []);

  const handleSubmit = async (actionId, observation) => {
    try {
      await api.put(`/actions/${actionId}`, {
        observation,
        status: 'answered',
      });
      fetchActions();
    } catch (err) {
      setError(err.response?.data?.error || 'Erro ao enviar resposta da ação.');
    }
  };

  return (
    <div className="page-container">
      <h1 className="page-title mb-6">Ações Corretivas</h1>

      {error && (
        <div className="bg-red-50 border border-red-200 text-red-600 px-4 py-3 rounded mb-6">
          {error}
        </div>
      )}

      {actions.map((action) => (
        <div key={action.id} className="border rounded-lg p-4 mb-4 shadow-sm bg-white">
          <h2 className="font-semibold text-lg">{action.environment?.name || 'Ambiente não informado'}</h2>
          <p><strong>Responsável:</strong> {action.responsible?.name || '-'}</p>
          <p><strong>Status:</strong> {action.status}</p>
          <p><strong>Prazo:</strong> {action.deadlineDate || '-'}</p>
          <p><strong>Descrição:</strong> {action.description}</p>
          {action.observation && <p><strong>Resposta:</strong> {action.observation}</p>}

          {['open', 'in_progress'].includes(action.status) && user?.id === action.employeeId && (
            <form
              className="mt-4"
              onSubmit={(e) => {
                e.preventDefault();
                handleSubmit(action.id, e.target.observation.value);
                e.target.reset();
              }}
            >
              <div className="mb-2">
                <label htmlFor={`observation-${action.id}`} className="form-label">Observação</label>
                <textarea id={`observation-${action.id}`} name="observation" className="form-input w-full" required />
              </div>
              <Button type="submit" variant="primary">Enviar Resposta</Button>
            </form>
          )}
        </div>
      ))}

      {actions.length === 0 && (
        <div className="text-center py-12 text-gray-500">
          Nenhuma ação corretiva disponível.
        </div>
      )}
    </div>
  );
};

export default CorrectiveActions;
