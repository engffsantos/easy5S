import React, { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { Save } from 'lucide-react';
import Button from '../components/common/Button';
import Card from '../components/common/Card';
import api from '../services/api';

const EvaluationForm = () => {
  const navigate = useNavigate();
  const [environments, setEnvironments] = useState([]);
  const [selectedEnvironmentId, setSelectedEnvironmentId] = useState('');
  const [questions, setQuestions] = useState([]);
  const [answers, setAnswers] = useState([]);
  const [error, setError] = useState('');
  const [isLoading, setIsLoading] = useState(false);

  const user = JSON.parse(localStorage.getItem('user'));

  useEffect(() => {
    const fetchInitialData = async () => {
      try {
        const [envRes, qstRes] = await Promise.all([
          api.get('/environments/'),
          api.get('/questions/')
        ]);
        setEnvironments(envRes.data);
        setQuestions(qstRes.data);
      } catch (err) {
        setError('Erro ao carregar dados iniciais.');
      }
    };
    fetchInitialData();
  }, []);

  const updateAnswer = (questionId, changes) => {
    setAnswers(prev => {
      const existing = prev.find(answer => answer.questionId === questionId);
      if (existing) {
        return prev.map(answer => answer.questionId === questionId ? { ...answer, ...changes } : answer);
      }
      return [...prev, { questionId, observation: '', ...changes }];
    });
  };

  const getAnswer = (questionId) => answers.find(answer => answer.questionId === questionId) || {};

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

    setIsLoading(true);
    try {
      await api.post('/evaluations/', {
        environmentId: selectedEnvironmentId,
        inspectorId: user.id,
        date: new Date().toISOString().split('T')[0],
        answers: completeAnswers,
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
          return (
            <Card key={q.id}>
              <div className="mb-2 font-semibold">{q.text}</div>
              <div className="mb-2">
                {[0, 1, 2, 3, 4, 5].map(score => (
                  <button
                    type="button"
                    key={score}
                    onClick={() => updateAnswer(q.id, { score })}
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
