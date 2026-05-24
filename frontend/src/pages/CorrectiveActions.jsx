import React, { useEffect, useState } from 'react';
import Button from '../components/common/Button';
import api from '../services/api';

const statusLabels = {
  open: 'Aberta',
  in_progress: 'Em andamento',
  answered: 'Respondida',
  approved: 'Aprovada',
  rejected: 'Rejeitada',
};

const eventLabels = {
  created: 'Criada',
  answered: 'Respondida',
  approved: 'Aprovada',
  rejected: 'Rejeitada',
  reopened: 'Reaberta',
  status_updated: 'Atualizada',
};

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

  const canReview = ['admin', 'manager', 'inspector'].includes(user?.role);

  const handleSubmit = async (actionId, observation) => {
    try {
      await api.post(`/actions/${actionId}/respond`, {
        observation,
      });
      fetchActions();
    } catch (err) {
      setError(err.response?.data?.error || 'Erro ao enviar resposta da ação.');
    }
  };

  const handleTransition = async (actionId, transition, observation = '') => {
    try {
      await api.post(`/actions/${actionId}/${transition}`, {
        observation,
      });
      fetchActions();
    } catch (err) {
      setError(err.response?.data?.error || 'Erro ao atualizar ação corretiva.');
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
          <div className="flex items-start justify-between gap-3">
            <div>
              <h2 className="font-semibold text-lg">{action.environment?.name || 'Ambiente não informado'}</h2>
              <p className="text-sm text-gray-600"><strong>Responsável:</strong> {action.responsible?.name || '-'}</p>
            </div>
            <span className="text-xs font-medium px-2 py-1 rounded bg-blue-100 text-blue-800">
              {statusLabels[action.status] || action.status}
            </span>
          </div>

          <div className="mt-3 space-y-1">
            <p><strong>Prazo:</strong> {action.deadlineDate || '-'}</p>
            <p><strong>Descrição:</strong> {action.description}</p>
            {action.observation && <p><strong>Resposta/observação:</strong> {action.observation}</p>}
          </div>

          {['open', 'in_progress', 'rejected'].includes(action.status) && user?.id === action.employeeId && (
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

          {canReview && (
            <div className="flex flex-wrap gap-2 mt-4 pt-4 border-t">
              {action.status === 'answered' && (
                <>
                  <Button size="sm" variant="success" onClick={() => handleTransition(action.id, 'approve')}>
                    Aprovar
                  </Button>
                  <Button size="sm" variant="danger" onClick={() => handleTransition(action.id, 'reject')}>
                    Rejeitar
                  </Button>
                </>
              )}
              {action.status === 'rejected' && (
                <Button size="sm" variant="outline" onClick={() => handleTransition(action.id, 'reopen')}>
                  Reabrir
                </Button>
              )}
            </div>
          )}

          {(action.events || []).length > 0 && (
            <div className="mt-4 pt-4 border-t">
              <h3 className="text-sm font-medium text-gray-700 mb-2">Histórico</h3>
              <div className="space-y-1">
                {action.events.map(event => (
                  <div key={event.id} className="text-sm text-gray-500">
                    {eventLabels[event.eventType] || event.eventType}: {event.fromStatus || '-'} → {event.toStatus || '-'}
                    {event.createdAt ? ` em ${new Date(event.createdAt).toLocaleString()}` : ''}
                  </div>
                ))}
              </div>
            </div>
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
