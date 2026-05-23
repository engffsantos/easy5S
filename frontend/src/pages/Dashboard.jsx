import React, { useEffect, useState } from 'react';
import { Calendar, Clipboard } from 'lucide-react';
import { Link } from 'react-router-dom';
import Card from '../components/common/Card';
import PillarChart from '../components/charts/PillarChart';
import EnvironmentScoreChart from '../components/charts/EnvironmentScoreChart';
import Button from '../components/common/Button';
import { useAuth } from '../context/AuthContext';
import api from '../services/api';

const Dashboard = () => {
  const { user } = useAuth();
  const [stats, setStats] = useState({
    totalEnvironments: 0,
    totalEvaluations: 0,
    recentEvaluations: 0,
    averageScore: 0,
    environmentScores: [],
    pillarScores: [],
  });
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    const fetchData = async () => {
      try {
        const response = await api.get('/dashboard/summary');
        setStats(response.data);
      } catch (err) {
        setError('Não foi possível carregar o dashboard.');
      } finally {
        setIsLoading(false);
      }
    };

    fetchData();
  }, []);

  if (isLoading) {
    return <div className="page-container text-gray-500">Carregando dashboard...</div>;
  }

  return (
    <div className="page-container">
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between mb-8">
        <h1 className="page-title mb-2 sm:mb-0">Dashboard</h1>
        {user?.role !== 'student' && (
          <div className="flex space-x-3">
            <Link to="/evaluations/new">
              <Button variant="primary" leftIcon={<Clipboard className="h-4 w-4" />}>Nova Avaliação</Button>
            </Link>
            <Link to="/calendar">
              <Button variant="outline" leftIcon={<Calendar className="h-4 w-4" />}>Ver Calendário</Button>
            </Link>
          </div>
        )}
      </div>

      {error && (
        <div className="bg-red-50 border border-red-200 text-red-600 px-4 py-3 rounded mb-6">
          {error}
        </div>
      )}

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-6">
        <Card className="flex flex-col">
          <h3 className="text-sm font-medium text-gray-500 mb-2">Média Geral</h3>
          <div className="flex items-end">
            <span className="text-3xl font-bold">{Number(stats.averageScore || 0).toFixed(1)}</span>
            <span className="text-lg text-gray-500 ml-1">/5</span>
          </div>
        </Card>

        <Card className="flex flex-col">
          <h3 className="text-sm font-medium text-gray-500 mb-2">Total de Avaliações</h3>
          <span className="text-3xl font-bold">{stats.totalEvaluations}</span>
        </Card>

        <Card className="flex flex-col">
          <h3 className="text-sm font-medium text-gray-500 mb-2">Avaliações Recentes</h3>
          <div>
            <span className="text-3xl font-bold">{stats.recentEvaluations}</span>
            <span className="text-sm text-gray-500 ml-2">/ último mês</span>
          </div>
        </Card>

        <Card className="flex flex-col">
          <h3 className="text-sm font-medium text-gray-500 mb-2">Ambientes</h3>
          <span className="text-3xl font-bold">{stats.totalEnvironments}</span>
        </Card>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6 mb-6">
        <Card title="Pontuação por Pilar" className="lg:col-span-1">
          {stats.pillarScores.length > 0 ? (
            <PillarChart scores={stats.pillarScores} height={280} />
          ) : (
            <div className="h-60 flex items-center justify-center text-gray-500">
              Nenhuma avaliação encontrada
            </div>
          )}
        </Card>

        <Card title="Pontuação por Ambiente" className="lg:col-span-2">
          {stats.environmentScores.length > 0 ? (
            <EnvironmentScoreChart environments={stats.environmentScores.slice(0, 6)} height={260} />
          ) : (
            <div className="h-60 flex items-center justify-center text-gray-500">
              Nenhum ambiente avaliado
            </div>
          )}
        </Card>
      </div>
    </div>
  );
};

export default Dashboard;
