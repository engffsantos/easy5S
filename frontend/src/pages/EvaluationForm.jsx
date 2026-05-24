import React, { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { Save } from 'lucide-react';
import Button from '../components/common/Button';
import Card from '../components/common/Card';
import api from '../services/api';

const deadlineTypes = {
  short: 'Curto',
  medium: 'Médio',
  long: 'Longo',
};

const EvaluationForm = () => {
  const navigate = useNavigate();
  const [environments, setEnvironments] = useState([]);
  const [employees, setEmployees] = useState([]);
  const [selectedEnvironmentId, setSelectedEnvironmentId] = useState('');
  const [questions, setQuestions] = useState([]);
  const [answers, setAnswers] = useState([]);
  const [correctiveActions, setCorrectiveActions] = useState({});
  const [error, setError] = useState('');
  const [isLoading, setIsLoading] = useState(false);

  const user = JSON.parse(localStorage.getItem('user'));
  const responsibleEmployees = employees.filter(employee => employee.role === 'responsible');

  useEffect(() => {
    const fetchInitialData = async () => {
      try {
        const [envRes, qstRes, empRes] = await Promise.all([
          api.get('/environments/'),
          api.get('/questions/'),
          api.get('/employees/')
        ]);
        setEnvironments(envRes.data);
        setQuestions(qstRes.data);
        setEmployees(empRes.data);
      } catch (err) {
        setError('Erro ao carregar dados iniciais.');
      }
    };
    fetchInitialData();
  }, []);

  const updateCorrectiveAction = (questionId, changes) => {
    setCorrectiveActions(prev => ({
      ...prev,
      [questionId]: {
        enabled: false,
        employeeId: '',
        deadlineType: 'short',
        deadlineDate: '',
        description: '',
        ...(prev[questionId] || {}),
        ...changes,
      },
    }));
  };

  const updateAnswer = (questionId, changes) => {
    setAnswers(prev => {
      const existing = prev.find(answer => answer.questionId === questionId);
      const nextAnswer = existing ? { ...existing, ...changes } : { questionId, observation: '', ...changes };
      const nextAnswers = existing
        ? prev.map(answer => answer.questionId === questionId ? nextAnswer : answer)
        : [...prev, nextAnswer];

      return nextAnswers;
    });
  };

  const getAnswer = (questionId) => answers.find(answer => answer.questionId === questionId) || {};
  const getCorrectiveAction = (questionId) => correctiveActions[questionId] || {
    enabled: false,
    employeeId: '',
    deadlineType: 'short',
    deadlineDate: '',
    description: '',
  };

  const buildCorrectiveActionsPayload = () => Object.entries(correctiveActions)
    .filter(([questionId, action]) => {
      const answer = getAnswer(questionId);
      return action.enabled && answer.score !== undefined && answer.score <= 3;
    })
    .map(([questionId, action]) => ({
      questionId,
      employeeId: action.employeeId,
      description: action.description,
      deadlineType: action.deadlineType,
      deadlineDate: action.deadlineDate,
    }));

  const validateCorrectiveActions = () => {
    const selectedActions = buildCorrectiveActionsPayload();
    for (const action of selectedActions) {
      if (!action.employeeId || !action.description || !action.deadlineType || !action.deadlineDate) {
        return 'Preencha responsável, prazo e descrição em todas as ações corretivas marcadas.';
      }
    }
    return '';
  };

  const handleSubmit = async () => {
    setError('');
    const completeAnswers = answers.filter(answer => answer.score !== undefined && answer.score !== null);

    if (!selectedEnvironmentId) {
      setError('Selecione um ambiente.');
      return;
    }

    if (completeAnswers.length === 0) {
      setError('Responda pelo menos uma pergunta.');
      return;
    }

    const correctiveActionError = validateCorrectiveActions();
    if (correctiveActionError) {
      setError(correctiveActionError);
      return;
    }

    setIsLoading(true);
    try {
      await api.post('/evaluations/', {
        environmentId: selectedEnvironmentId,
        inspectorId: user.id,
        date: new Date().toISOString().split('T')[0],
        answers: completeAnswers,
        correctiveActions: buildCorrectiveActionsPayload(),
        status: 'completed'
      });
      navigate('/evaluations');
    } catch (err) {
      setError(err.response?.data?.error || 'Erro ao enviar avaliação.');
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="page-container max-w-3xl mx-auto">
      <h1 className="page-title">Nova Avaliação</h1>

      {error && (
        <div className="bg-red-50 border border-red-200 text-red-600 px-4 py-3 rounded mb-6">
          {error}
        </div>
      )}

      <div className="my-4">
        <label className="form-label">Ambiente</label>
        <select
          className="form-select"
          value={selectedEnvironmentId}
          onChange={e => setSelectedEnvironmentId(e.target.value)}
        >
          <option value="">Selecione um ambiente</option>
          {environments.map(env => (
            <option key={env.id} value={env.id}>{env.name}</option>
          ))}
        </select>
      </div>

      <div className="space-y-6">
        {questions.map(q => {
          const answer = getAnswer(q.id);
          const correctiveAction = getCorrectiveAction(q.id);
          const canRequestAction = answer.score !== undefined && answer.score <= 3;
          const isCritical = answer.score !== undefined && answer.score <= 2;

          return (
            <Card key={q.id}>
              <div className="mb-2 font-semibold">{q.text}</div>
              <div className="mb-2">
                {[0, 1, 2, 3, 4, 5].map(score => (
                  <button
                    type="button"
                    key={score}
                    onClick={() => {
                      updateAnswer(q.id, { score });
                      if (score >= 4) {
                        updateCorrectiveAction(q.id, { enabled: false });
                      }
                    }}
                    className={`mr-2 w-8 h-8 rounded-full ${
                      answer.score === score ? 'bg-blue-500 text-white' : 'bg-gray-200 hover:bg-blue-500 hover:text-white'
                    }`}
                  >
                    {score}
                  </button>
                ))}
              </div>
              <textarea
                className="form-input w-full"
                placeholder="Observações"
                value={answer.observation || ''}
                onChange={(e) => updateAnswer(q.id, { observation: e.target.value })}
              />

              {canRequestAction && (
                <div className="mt-4 border-t pt-4">
                  {isCritical && (
                    <p className="text-sm text-amber-700 mb-3">
                      Nota crítica detectada. Você pode solicitar uma ação corretiva para esta resposta.
                    </p>
                  )}

                  <label className="inline-flex items-center text-sm font-medium text-gray-700">
                    <input
                      type="checkbox"
                      className="mr-2"
                      checked={correctiveAction.enabled}
                      onChange={(e) => updateCorrectiveAction(q.id, { enabled: e.target.checked })}
                    />
                    Solicitar ação corretiva
                  </label>

                  {correctiveAction.enabled && (
                    <div className="grid grid-cols-1 md:grid-cols-2 gap-3 mt-3">
                      <div>
                        <label className="form-label">Responsável</label>
                        <select
                          className="form-select"
                          value={correctiveAction.employeeId}
                          onChange={(e) => updateCorrectiveAction(q.id, { employeeId: e.target.value })}
                        >
                          <option value="">Selecione...</option>
                          {responsibleEmployees.map(employee => (
                            <option key={employee.id} value={employee.id}>
                              {employee.fullName || employee.name}
                            </option>
                          ))}
                        </select>
                      </div>

                      <div>
                        <label className="form-label">Tipo de prazo</label>
                        <select
                          className="form-select"
                          value={correctiveAction.deadlineType}
                          onChange={(e) => updateCorrectiveAction(q.id, { deadlineType: e.target.value })}
                        >
                          {Object.entries(deadlineTypes).map(([value, label]) => (
                            <option key={value} value={value}>{label}</option>
                          ))}
                        </select>
                      </div>

                      <div>
                        <label className="form-label">Data limite</label>
                        <input
                          type="date"
                          className="form-input"
                          value={correctiveAction.deadlineDate}
                          onChange={(e) => updateCorrectiveAction(q.id, { deadlineDate: e.target.value })}
                        />
                      </div>

                      <div className="md:col-span-2">
                        <label className="form-label">Descrição da ação</label>
                        <textarea
                          className="form-input w-full"
                          value={correctiveAction.description}
                          onChange={(e) => updateCorrectiveAction(q.id, { description: e.target.value })}
                          placeholder="Descreva a ação corretiva necessária"
                        />
                      </div>
                    </div>
                  )}
                </div>
              )}
            </Card>
          );
        })}
      </div>

      {questions.length === 0 && (
        <div className="text-center py-12 text-gray-500">
          Nenhuma pergunta ativa encontrada.
        </div>
      )}

      <div className="mt-6">
        <Button onClick={handleSubmit} leftIcon={<Save className="w-4 h-4" />} isLoading={isLoading}>
          Enviar Avaliação
        </Button>
      </div>
    </div>
  );
};

export default EvaluationForm;
