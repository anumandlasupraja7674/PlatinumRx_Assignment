"import { useState, useEffect } from \"react\";
import \"@/App.css\";
import axios from \"axios\";

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

function App() {
  const [activeSection, setActiveSection] = useState(\"home\");
  const [activeSQLTab, setActiveSQLTab] = useState(\"hotel\");
  const [hotelQuestions, setHotelQuestions] = useState([]);
  const [clinicQuestions, setClinicQuestions] = useState([]);
  const [queryResult, setQueryResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  // Python states
  const [timeInput, setTimeInput] = useState(\"130\");
  const [timeResult, setTimeResult] = useState(null);
  const [duplicateInput, setDuplicateInput] = useState(\"hello\");
  const [duplicateResult, setDuplicateResult] = useState(null);

  // Spreadsheet state
  const [spreadsheetData, setSpreadsheetData] = useState(null);

  useEffect(() => {
    fetchQuestions();
    fetchSpreadsheetData();
  }, []);

  const fetchQuestions = async () => {
    try {
      const [hotelRes, clinicRes] = await Promise.all([
        axios.get(`${API}/sql/hotel/questions`),
        axios.get(`${API}/sql/clinic/questions`)
      ]);
      setHotelQuestions(hotelRes.data.questions);
      setClinicQuestions(clinicRes.data.questions);
    } catch (err) {
      console.error(\"Error fetching questions:\", err);
    }
  };

  const fetchSpreadsheetData = async () => {
    try {
      const res = await axios.get(`${API}/spreadsheet/analysis`);
      setSpreadsheetData(res.data);
    } catch (err) {
      console.error(\"Error fetching spreadsheet data:\", err);
    }
  };

  const executeQuery = async (query, system) => {
    setLoading(true);
    setError(null);
    try {
      const endpoint = system === \"hotel\" ? \"/sql/hotel/execute\" : \"/sql/clinic/execute\";
      const res = await axios.post(`${API}${endpoint}`, { query });
      setQueryResult(res.data);
    } catch (err) {
      setError(err.response?.data?.detail || \"Error executing query\");
      setQueryResult(null);
    } finally {
      setLoading(false);
    }
  };

  const convertTime = async () => {
    try {
      const res = await axios.post(`${API}/python/time-converter`, {
        minutes: parseInt(timeInput)
      });
      setTimeResult(res.data);
    } catch (err) {
      console.error(\"Error converting time:\", err);
    }
  };

  const removeDuplicates = async () => {
    try {
      const res = await axios.post(`${API}/python/remove-duplicates`, {
        text: duplicateInput
      });
      setDuplicateResult(res.data);
    } catch (err) {
      console.error(\"Error removing duplicates:\", err);
    }
  };

  const renderHome = () => (
    <div className=\"space-y-8\">
      <div className=\"text-center space-y-4\">
        <h1 className=\"text-5xl font-bold text-gray-800\" data-testid=\"portfolio-title\">
          Data Analyst Portfolio
        </h1>
        <p className=\"text-xl text-gray-600\">
          Interactive Dashboard Showcasing SQL, Python & Spreadsheet Skills
        </p>
      </div>

      <div className=\"grid md:grid-cols-3 gap-6 mt-12\">
        <div 
          onClick={() => setActiveSection(\"sql\")}
          className=\"bg-gradient-to-br from-blue-500 to-blue-600 text-white p-8 rounded-xl shadow-lg cursor-pointer hover:scale-105 transition-transform\"
          data-testid=\"sql-card\"
        >
          <div className=\"text-4xl mb-4\">📊</div>
          <h3 className=\"text-2xl font-bold mb-2\">SQL Proficiency</h3>
          <p className=\"text-blue-100\">
            Complex queries for Hotel & Clinic management systems with 10 real-world scenarios
          </p>
          <button className=\"mt-4 bg-white text-blue-600 px-4 py-2 rounded-lg font-semibold hover:bg-blue-50\">
            Explore SQL →
          </button>
        </div>

        <div 
          onClick={() => setActiveSection(\"python\")}
          className=\"bg-gradient-to-br from-green-500 to-green-600 text-white p-8 rounded-xl shadow-lg cursor-pointer hover:scale-105 transition-transform\"
          data-testid=\"python-card\"
        >
          <div className=\"text-4xl mb-4\">🐍</div>
          <h3 className=\"text-2xl font-bold mb-2\">Python Proficiency</h3>
          <p className=\"text-green-100\">
            Data manipulation scripts with interactive execution and live results
          </p>
          <button className=\"mt-4 bg-white text-green-600 px-4 py-2 rounded-lg font-semibold hover:bg-green-50\">
            Run Python →
          </button>
        </div>

        <div 
          onClick={() => setActiveSection(\"spreadsheet\")}
          className=\"bg-gradient-to-br from-purple-500 to-purple-600 text-white p-8 rounded-xl shadow-lg cursor-pointer hover:scale-105 transition-transform\"
          data-testid=\"spreadsheet-card\"
        >
          <div className=\"text-4xl mb-4\">📈</div>
          <h3 className=\"text-2xl font-bold mb-2\">Spreadsheet Analysis</h3>
          <p className=\"text-purple-100\">
            Advanced Excel formulas, VLOOKUP, and time-based analysis
          </p>
          <button className=\"mt-4 bg-white text-purple-600 px-4 py-2 rounded-lg font-semibold hover:bg-purple-50\">
            View Analysis →
          </button>
        </div>
      </div>

      <div className=\"mt-12 bg-gray-50 p-8 rounded-xl\">
        <h2 className=\"text-2xl font-bold text-gray-800 mb-4\">📁 Project Structure</h2>
        <pre className=\"bg-gray-800 text-green-400 p-4 rounded-lg overflow-x-auto text-sm\">
{`Data_Analyst_Assignment/
├── SQL/
│   ├── 01_Hotel_Schema_Setup.sql
│   ├── 02_Hotel_Queries.sql
│   ├── 03_Clinic_Schema_Setup.sql
│   └── 04_Clinic_Queries.sql
├── Python/
│   ├── 01_Time_Converter.py
│   └── 02_Remove_Duplicates.py
└── Spreadsheets/
    └── README.md`}
        </pre>
      </div>
    </div>
  );

  const renderSQL = () => {
    const questions = activeSQLTab === \"hotel\" ? hotelQuestions : clinicQuestions;
    const system = activeSQLTab;

    return (
      <div className=\"space-y-6\">
        <div className=\"flex items-center justify-between\">
          <h2 className=\"text-3xl font-bold text-gray-800\" data-testid=\"sql-section-title\">
            SQL Proficiency
          </h2>
          <button 
            onClick={() => setActiveSection(\"home\")}
            className=\"text-gray-600 hover:text-gray-800\"
            data-testid=\"back-to-home-btn\"
          >
            ← Back to Home
          </button>
        </div>

        <div className=\"flex gap-4 border-b border-gray-200\">
          <button
            onClick={() => {
              setActiveSQLTab(\"hotel\");
              setQueryResult(null);
              setError(null);
            }}
            className={`px-6 py-3 font-semibold transition-colors ${
              activeSQLTab === \"hotel\"
                ? \"border-b-2 border-blue-500 text-blue-600\"
                : \"text-gray-500 hover:text-gray-700\"
            }`}
            data-testid=\"hotel-tab\"
          >
            🏨 Hotel Management
          </button>
          <button
            onClick={() => {
              setActiveSQLTab(\"clinic\");
              setQueryResult(null);
              setError(null);
            }}
            className={`px-6 py-3 font-semibold transition-colors ${
              activeSQLTab === \"clinic\"
                ? \"border-b-2 border-green-500 text-green-600\"
                : \"text-gray-500 hover:text-gray-700\"
            }`}
            data-testid=\"clinic-tab\"
          >
            🏥 Clinic Management
          </button>
        </div>

        <div className=\"space-y-6\">
          {questions.map((q, idx) => (
            <div key={q.id} className=\"bg-white border border-gray-200 rounded-xl shadow-sm overflow-hidden\">
              <div className=\"bg-gradient-to-r from-gray-50 to-gray-100 px-6 py-4 border-b border-gray-200\">
                <h3 className=\"text-xl font-bold text-gray-800\">
                  Question {idx + 1}: {q.title}
                </h3>
                <p className=\"text-gray-600 mt-1\">{q.description}</p>
              </div>
              
              <div className=\"p-6 space-y-4\">
                <div>
                  <div className=\"flex items-center justify-between mb-2\">
                    <label className=\"text-sm font-semibold text-gray-700\">SQL Query:</label>
                    <button
                      onClick={() => executeQuery(q.query, system)}
                      disabled={loading}
                      className=\"bg-blue-600 text-white px-4 py-2 rounded-lg hover:bg-blue-700 disabled:bg-gray-400 transition-colors font-semibold\"
                      data-testid={`run-query-btn-${q.id}`}
                    >
                      {loading ? \"Running...\" : \"▶ Run Query\"}
                    </button>
                  </div>
                  <pre className=\"bg-gray-900 text-green-400 p-4 rounded-lg overflow-x-auto text-sm\">
                    {q.query}
                  </pre>
                </div>
              </div>
            </div>
          ))}
        </div>

        {error && (
          <div className=\"bg-red-50 border border-red-200 text-red-700 px-6 py-4 rounded-lg\" data-testid=\"error-message\">
            <strong>Error:</strong> {error}
          </div>
        )}

        {queryResult && (
          <div className=\"bg-white border border-gray-200 rounded-xl shadow-lg overflow-hidden\" data-testid=\"query-results\">
            <div className=\"bg-gradient-to-r from-green-500 to-green-600 text-white px-6 py-4\">
              <h3 className=\"text-xl font-bold\">Query Results</h3>
              <p className=\"text-green-100\">{queryResult.row_count} rows returned</p>
            </div>
            <div className=\"overflow-x-auto\">
              <table className=\"w-full\">
                <thead className=\"bg-gray-50\">
                  <tr>
                    {queryResult.columns.map((col, idx) => (
                      <th key={idx} className=\"px-6 py-3 text-left text-xs font-semibold text-gray-700 uppercase tracking-wider border-b border-gray-200\">
                        {col}
                      </th>
                    ))}
                  </tr>
                </thead>
                <tbody className=\"divide-y divide-gray-200\">
                  {queryResult.rows.map((row, rowIdx) => (
                    <tr key={rowIdx} className=\"hover:bg-gray-50\">
                      {row.map((cell, cellIdx) => (
                        <td key={cellIdx} className=\"px-6 py-4 text-sm text-gray-700\">
                          {cell !== null ? String(cell) : <span className=\"text-gray-400 italic\">null</span>}
                        </td>
                      ))}
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        )}
      </div>
    );
  };

  const renderPython = () => (
    <div className=\"space-y-6\">
      <div className=\"flex items-center justify-between\">
        <h2 className=\"text-3xl font-bold text-gray-800\" data-testid=\"python-section-title\">
          Python Proficiency
        </h2>
        <button 
          onClick={() => setActiveSection(\"home\")}
          className=\"text-gray-600 hover:text-gray-800\"
        >
          ← Back to Home
        </button>
      </div>

      {/* Time Converter */}
      <div className=\"bg-white border border-gray-200 rounded-xl shadow-lg overflow-hidden\">
        <div className=\"bg-gradient-to-r from-blue-500 to-blue-600 text-white px-6 py-4\">
          <h3 className=\"text-2xl font-bold\">1. Time Converter</h3>
          <p className=\"text-blue-100 mt-1\">Convert minutes to human readable format</p>
        </div>
        
        <div className=\"p-6 space-y-4\">
          <div>
            <label className=\"block text-sm font-semibold text-gray-700 mb-2\">
              Enter Minutes:
            </label>
            <div className=\"flex gap-3\">
              <input
                type=\"number\"
                value={timeInput}
                onChange={(e) => setTimeInput(e.target.value)}
                className=\"flex-1 px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent\"
                placeholder=\"e.g., 130\"
                data-testid=\"time-input\"
              />
              <button
                onClick={convertTime}
                className=\"bg-blue-600 text-white px-6 py-2 rounded-lg hover:bg-blue-700 font-semibold\"
                data-testid=\"convert-time-btn\"
              >
                Convert
              </button>
            </div>
          </div>

          {timeResult && (
            <div className=\"mt-4 space-y-3\">
              <div className=\"bg-green-50 border border-green-200 rounded-lg p-4\">
                <div className=\"text-sm text-green-700 font-semibold mb-1\">Input:</div>
                <div className=\"text-lg text-green-900\">{timeResult.input} minutes</div>
              </div>
              <div className=\"bg-blue-50 border border-blue-200 rounded-lg p-4\">
                <div className=\"text-sm text-blue-700 font-semibold mb-1\">Output:</div>
                <div className=\"text-2xl text-blue-900 font-bold\" data-testid=\"time-result\">
                  {timeResult.output}
                </div>
              </div>
              <div>
                <div className=\"text-sm font-semibold text-gray-700 mb-2\">Python Code:</div>
                <pre className=\"bg-gray-900 text-green-400 p-4 rounded-lg overflow-x-auto text-sm\">
                  {timeResult.code}
                </pre>
              </div>
            </div>
          )}

          <div className=\"bg-gray-50 p-4 rounded-lg\">
            <div className=\"text-sm font-semibold text-gray-700 mb-2\">Examples:</div>
            <div className=\"space-y-1 text-sm text-gray-600\">
              <div>• 130 → \"2 hrs 10 minutes\"</div>
              <div>• 110 → \"1 hr 50 minutes\"</div>
              <div>• 60 → \"1 hr\"</div>
            </div>
          </div>
        </div>
      </div>

      {/* Remove Duplicates */}
      <div className=\"bg-white border border-gray-200 rounded-xl shadow-lg overflow-hidden\">
        <div className=\"bg-gradient-to-r from-green-500 to-green-600 text-white px-6 py-4\">
          <h3 className=\"text-2xl font-bold\">2. Remove Duplicates</h3>
          <p className=\"text-green-100 mt-1\">Remove duplicate characters from string using loops</p>
        </div>
        
        <div className=\"p-6 space-y-4\">
          <div>
            <label className=\"block text-sm font-semibold text-gray-700 mb-2\">
              Enter Text:
            </label>
            <div className=\"flex gap-3\">
              <input
                type=\"text\"
                value={duplicateInput}
                onChange={(e) => setDuplicateInput(e.target.value)}
                className=\"flex-1 px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-green-500 focus:border-transparent\"
                placeholder=\"e.g., hello\"
                data-testid=\"duplicate-input\"
              />
              <button
                onClick={removeDuplicates}
                className=\"bg-green-600 text-white px-6 py-2 rounded-lg hover:bg-green-700 font-semibold\"
                data-testid=\"remove-duplicates-btn\"
              >
                Remove
              </button>
            </div>
          </div>

          {duplicateResult && (
            <div className=\"mt-4 space-y-3\">
              <div className=\"bg-gray-50 border border-gray-200 rounded-lg p-4\">
                <div className=\"text-sm text-gray-700 font-semibold mb-1\">Input:</div>
                <div className=\"text-lg text-gray-900 font-mono\">\"{duplicateResult.input}\"</div>
              </div>
              <div className=\"bg-green-50 border border-green-200 rounded-lg p-4\">
                <div className=\"text-sm text-green-700 font-semibold mb-1\">Output:</div>
                <div className=\"text-2xl text-green-900 font-bold font-mono\" data-testid=\"duplicate-result\">
                  \"{duplicateResult.output}\"
                </div>
              </div>
              <div>
                <div className=\"text-sm font-semibold text-gray-700 mb-2\">Python Code:</div>
                <pre className=\"bg-gray-900 text-green-400 p-4 rounded-lg overflow-x-auto text-sm\">
                  {duplicateResult.code}
                </pre>
              </div>
            </div>
          )}

          <div className=\"bg-gray-50 p-4 rounded-lg\">
            <div className=\"text-sm font-semibold text-gray-700 mb-2\">Examples:</div>
            <div className=\"space-y-1 text-sm text-gray-600 font-mono\">
              <div>• \"hello\" → \"helo\"</div>
              <div>• \"programming\" → \"progamin\"</div>
              <div>• \"mississippi\" → \"misp\"</div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );

  const renderSpreadsheet = () => (
    <div className=\"space-y-6\">
      <div className=\"flex items-center justify-between\">
        <h2 className=\"text-3xl font-bold text-gray-800\" data-testid=\"spreadsheet-section-title\">
          Spreadsheet Proficiency
        </h2>
        <button 
          onClick={() => setActiveSection(\"home\")}
          className=\"text-gray-600 hover:text-gray-800\"
        >
          ← Back to Home
        </button>
      </div>

      {spreadsheetData && (
        <>
          {/* Task 1 */}
          <div className=\"bg-white border border-gray-200 rounded-xl shadow-lg overflow-hidden\">
            <div className=\"bg-gradient-to-r from-purple-500 to-purple-600 text-white px-6 py-4\">
              <h3 className=\"text-2xl font-bold\">Task 1: Populate ticket_created_at Column</h3>
              <p className=\"text-purple-100 mt-1\">Use VLOOKUP to fill feedbacks table with ticket creation dates</p>
            </div>
            
            <div className=\"p-6 space-y-4\">
              <div className=\"bg-purple-50 border border-purple-200 rounded-lg p-4\">
                <div className=\"text-sm font-semibold text-purple-900 mb-2\">VLOOKUP Formula:</div>
                <pre className=\"bg-gray-900 text-green-400 p-3 rounded text-sm overflow-x-auto\">
                  {spreadsheetData.vlookup_formula}
                </pre>
              </div>

              <div>
                <div className=\"text-sm font-semibold text-gray-700 mb-2\">Sample Ticket Data:</div>
                <div className=\"overflow-x-auto\">
                  <table className=\"w-full border border-gray-300 text-sm\">
                    <thead className=\"bg-gray-100\">
                      <tr>
                        <th className=\"border border-gray-300 px-4 py-2\">ticket_id</th>
                        <th className=\"border border-gray-300 px-4 py-2\">created_at</th>
                        <th className=\"border border-gray-300 px-4 py-2\">closed_at</th>
                        <th className=\"border border-gray-300 px-4 py-2\">outlet_id</th>
                        <th className=\"border border-gray-300 px-4 py-2\">cms_id</th>
                      </tr>
                    </thead>
                    <tbody>
                      {spreadsheetData.ticket_data.map((ticket, idx) => (
                        <tr key={idx} className=\"hover:bg-gray-50\">
                          <td className=\"border border-gray-300 px-4 py-2\">{ticket.ticket_id}</td>
                          <td className=\"border border-gray-300 px-4 py-2\">{ticket.created_at}</td>
                          <td className=\"border border-gray-300 px-4 py-2\">{ticket.closed_at}</td>
                          <td className=\"border border-gray-300 px-4 py-2\">{ticket.outlet_id}</td>
                          <td className=\"border border-gray-300 px-4 py-2\">{ticket.cms_id}</td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              </div>

              <div className=\"bg-blue-50 border border-blue-200 rounded-lg p-4\">
                <div className=\"text-sm font-semibold text-blue-900 mb-2\">Explanation:</div>
                <p className=\"text-blue-800\">{spreadsheetData.explanation.task1}</p>
              </div>
            </div>
          </div>

          {/* Task 2a */}
          <div className=\"bg-white border border-gray-200 rounded-xl shadow-lg overflow-hidden\">
            <div className=\"bg-gradient-to-r from-blue-500 to-blue-600 text-white px-6 py-4\">
              <h3 className=\"text-2xl font-bold\">Task 2a: Same Day Ticket Analysis</h3>
              <p className=\"text-blue-100 mt-1\">Count tickets created AND closed on the same day by outlet</p>
            </div>
            
            <div className=\"p-6 space-y-4\">
              <div className=\"bg-blue-50 border border-blue-200 rounded-lg p-4\">
                <div className=\"text-sm font-semibold text-blue-900 mb-2\">Results:</div>
                <div className=\"overflow-x-auto\">
                  <table className=\"w-full border border-gray-300 text-sm\">
                    <thead className=\"bg-gray-100\">
                      <tr>
                        <th className=\"border border-gray-300 px-4 py-2\">Outlet ID</th>
                        <th className=\"border border-gray-300 px-4 py-2\">Same Day Count</th>
                      </tr>
                    </thead>
                    <tbody>
                      {spreadsheetData.same_day_analysis.map((item, idx) => (
                        <tr key={idx} className=\"hover:bg-gray-50\">
                          <td className=\"border border-gray-300 px-4 py-2\">{item.outlet_id}</td>
                          <td className=\"border border-gray-300 px-4 py-2 text-center font-semibold\">{item.same_day_count}</td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              </div>

              <div className=\"bg-gray-50 border border-gray-200 rounded-lg p-4\">
                <div className=\"text-sm font-semibold text-gray-900 mb-2\">Formula Approach:</div>
                <pre className=\"bg-gray-900 text-green-400 p-3 rounded text-sm overflow-x-auto\">
{`Helper Column: =IF(INT(B2)=INT(C2), 1, 0)
Count Formula: =SUMIF(ticket!D:D, \"outlet_id\", ticket!F:F)`}
                </pre>
                <p className=\"text-gray-700 mt-2 text-sm\">{spreadsheetData.explanation.task2a}</p>
              </div>
            </div>
          </div>

          {/* Task 2b */}
          <div className=\"bg-white border border-gray-200 rounded-xl shadow-lg overflow-hidden\">
            <div className=\"bg-gradient-to-r from-green-500 to-green-600 text-white px-6 py-4\">
              <h3 className=\"text-2xl font-bold\">Task 2b: Same Hour Ticket Analysis</h3>
              <p className=\"text-green-100 mt-1\">Count tickets created AND closed in same hour of same day</p>
            </div>
            
            <div className=\"p-6 space-y-4\">
              <div className=\"bg-green-50 border border-green-200 rounded-lg p-4\">
                <div className=\"text-sm font-semibold text-green-900 mb-2\">Results:</div>
                <div className=\"overflow-x-auto\">
                  <table className=\"w-full border border-gray-300 text-sm\">
                    <thead className=\"bg-gray-100\">
                      <tr>
                        <th className=\"border border-gray-300 px-4 py-2\">Outlet ID</th>
                        <th className=\"border border-gray-300 px-4 py-2\">Same Hour Count</th>
                      </tr>
                    </thead>
                    <tbody>
                      {spreadsheetData.same_hour_analysis.map((item, idx) => (
                        <tr key={idx} className=\"hover:bg-gray-50\">
                          <td className=\"border border-gray-300 px-4 py-2\">{item.outlet_id}</td>
                          <td className=\"border border-gray-300 px-4 py-2 text-center font-semibold\">{item.same_hour_count}</td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              </div>

              <div className=\"bg-gray-50 border border-gray-200 rounded-lg p-4\">
                <div className=\"text-sm font-semibold text-gray-900 mb-2\">Formula Approach:</div>
                <pre className=\"bg-gray-900 text-green-400 p-3 rounded text-sm overflow-x-auto\">
{`Helper Column: =IF(AND(INT(B2)=INT(C2), HOUR(B2)=HOUR(C2)), 1, 0)
Count Formula: =SUMIF(ticket!D:D, \"outlet_id\", ticket!G:G)`}
                </pre>
                <p className=\"text-gray-700 mt-2 text-sm\">{spreadsheetData.explanation.task2b}</p>
              </div>
            </div>
          </div>
        </>
      )}
    </div>
  );

  return (
    <div className=\"min-h-screen bg-gradient-to-br from-gray-50 to-gray-100\">
      <div className=\"max-w-7xl mx-auto px-4 py-8\">
        {activeSection === \"home\" && renderHome()}
        {activeSection === \"sql\" && renderSQL()}
        {activeSection === \"python\" && renderPython()}
        {activeSection === \"spreadsheet\" && renderSpreadsheet()}
      </div>
    </div>
  );
}

export default App;
"