import { useEffect, useState } from "react";
import axios from "axios";

function App() {
  const [records, setRecords] = useState([]);

  const fetchRecords = async () => {
    const res = await axios.get("http://127.0.0.1:8000/api/records/");
    setRecords(res.data);
  };

  useEffect(() => {
    fetchRecords();
  }, []);

  const pullTravel = async () => {
    await axios.get("http://127.0.0.1:8000/api/travel/");
    fetchRecords();
  };

  const approve = async (id) => {
    await axios.post(`http://127.0.0.1:8000/api/approve/${id}/`);
    fetchRecords();
  };

  return (
    <div style={{ padding: "20px", fontFamily: "Arial" }}>
      <h2>Breathe ESG Dashboard</h2>

      <button onClick={pullTravel} style={{ marginBottom: "20px" }}>
        Pull Travel Data
      </button>

      <table border="1" cellPadding="8">
        <thead>
          <tr>
            <th>Activity</th>
            <th>Category</th>
            <th>Quantity</th>
            <th>Emissions</th>
            <th>Status</th>
            <th>Issue</th>
            <th>Action</th>
          </tr>
        </thead>

        <tbody>
          {records.map((r) => (
            <tr key={r.id}>
              <td>{r.activity_type}</td>
              <td>{r.category}</td>
              <td>
                {r.quantity} {r.unit}
              </td>
              <td>{r.emissions_kg_co2e}</td>
              <td>{r.status}</td>
              <td>{r.suspicious_reason}</td>
              <td>
                <button onClick={() => approve(r.id)}>Approve</button>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export default App;