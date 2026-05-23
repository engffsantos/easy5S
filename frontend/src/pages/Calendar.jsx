import React, { useEffect, useState } from 'react';
import FullCalendar from '@fullcalendar/react';
import dayGridPlugin from '@fullcalendar/daygrid';
import { format } from 'date-fns';
import { CalendarDays, Calendar as CalendarIcon } from 'lucide-react';
import Card from '../components/common/Card';
import api from '../services/api';

const Calendar = () => {
  const [evaluations, setEvaluations] = useState([]);
  const [environments, setEnvironments] = useState([]);
  const [inspectors, setInspectors] = useState([]);
  const [currentView, setCurrentView] = useState('calendar');
  const [error, setError] = useState('');

  useEffect(() => {
    const fetchData = async () => {
      try {
        const [evalRes, envRes, usersRes] = await Promise.all([
          api.get('/evaluations/'),
          api.get('/environments/'),
          api.get('/employees/'),
        ]);

        setEvaluations(evalRes.data);
        setEnvironments(envRes.data);
        setInspectors(usersRes.data.filter(user => user.role === 'inspector'));
      } catch (err) {
        setError('Erro ao carregar calendário.');
      }
    };

    fetchData();
  }, []);

  const calendarEvents = evaluations.map(evaluation => {
    const environment = environments.find(e => e.id === evaluation.environmentId);
    const inspector = inspectors.find(u => u.id === evaluation.inspectorId);
    return {
      id: evaluation.id,
      title: environment?.name || 'Ambiente',
      start: evaluation.date,
      end: evaluation.date,
      color: '#0056A4',
      extendedProps: {
        environmentName: environment?.name,
        inspectorName: inspector?.name || inspector?.fullName,
      },
    };
  });

  return (
    <div className="page-container">
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between mb-8">
        <h1 className="page-title mb-2 sm:mb-0">Calendário de Avaliações</h1>

        <div className="inline-flex rounded-md shadow-sm">
          <button
            type="button"
            className={`px-4 py-2 text-sm font-medium rounded-l-md ${
              currentView === 'calendar' ? 'bg-primary-500 text-white' : 'bg-white text-gray-700 hover:bg-gray-50'
            } border border-gray-300`}
            onClick={() => setCurrentView('calendar')}
          >
            <CalendarIcon className="h-4 w-4" />
          </button>
          <button
            type="button"
            className={`px-4 py-2 text-sm font-medium rounded-r-md ${
              currentView === 'list' ? 'bg-primary-500 text-white' : 'bg-white text-gray-700 hover:bg-gray-50'
            } border border-gray-300`}
            onClick={() => setCurrentView('list')}
          >
            <CalendarDays className="h-4 w-4" />
          </button>
        </div>
      </div>

      {error && (
        <div className="bg-red-50 border border-red-200 text-red-600 px-4 py-3 rounded mb-6">
          {error}
        </div>
      )}

      {currentView === 'calendar' ? (
        <Card className="p-0 overflow-hidden">
          <div className="p-4 border-b">
            <h2 className="text-lg font-semibold">Avaliações Realizadas</h2>
          </div>
          <div className="p-4">
            <FullCalendar
              plugins={[dayGridPlugin]}
              initialView="dayGridMonth"
              events={calendarEvents}
              headerToolbar={{ left: 'prev,next today', center: 'title', right: 'dayGridMonth' }}
              height="auto"
              eventContent={(eventInfo) => (
                <div className="p-1 text-xs">
                  <div className="font-semibold truncate">{eventInfo.event.title}</div>
                  <div className="text-xs truncate">{eventInfo.event.extendedProps.inspectorName}</div>
                </div>
              )}
            />
          </div>
        </Card>
      ) : (
        <Card>
          <h2 className="text-lg font-semibold mb-4">Histórico de Avaliações</h2>
          <div className="space-y-4">
            {evaluations.map(evaluation => {
              const environment = environments.find(e => e.id === evaluation.environmentId);
              const inspector = inspectors.find(u => u.id === evaluation.inspectorId);
              const evaluationDate = evaluation.date ? new Date(evaluation.date) : null;

              return (
                <div key={evaluation.id} className="flex items-center border rounded-lg p-3 hover:bg-gray-50">
                  <div className="w-12 h-12 rounded-lg flex items-center justify-center mr-3 bg-blue-100 text-blue-600">
                    <div className="text-center">
                      <div className="text-xs font-semibold">{evaluationDate ? format(evaluationDate, 'MMM') : '--'}</div>
                      <div className="text-lg font-bold">{evaluationDate ? format(evaluationDate, 'dd') : '--'}</div>
                    </div>
                  </div>
                  <div className="flex-1 min-w-0">
                    <div className="font-medium truncate">{environment?.name || 'Ambiente'}</div>
                    <div className="text-sm text-gray-500">Inspetor: {inspector?.name || inspector?.fullName || '-'}</div>
                    <div className="text-xs text-gray-400">{evaluationDate ? format(evaluationDate, 'dd/MM/yyyy') : '-'}</div>
                  </div>
                  <div className="ml-4 text-sm font-medium text-gray-700">
                    {Number(evaluation.averageScore || 0).toFixed(1)}/5
                  </div>
                </div>
              );
            })}
          </div>

          {evaluations.length === 0 && (
            <div className="text-center text-gray-500 py-4">Não há avaliações registradas.</div>
          )}
        </Card>
      )}
    </div>
  );
};

export default Calendar;
