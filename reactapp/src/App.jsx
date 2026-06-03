import "./style.css";

function App() {
  const siteProps = {
    name: "Srinaya",
    title: "ReactJS Developer",
    organization: "Accenture",
    email: "srinaya@example.com",
  };

  return (
    <div className="container">
      <h1>{siteProps.name}</h1>
      <h2>{siteProps.title}</h2>
      <h3>{siteProps.organization}</h3>
      <p>{siteProps.email}</p>

      <div className="social-icons">
        <span>🔗 LinkedIn</span>
        <span>💻 GitHub</span>
        <span>🐦 Twitter</span>
      </div>
    </div>
  );
}

export default App;