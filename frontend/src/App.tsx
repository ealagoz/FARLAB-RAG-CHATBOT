// import DocumentList from './components/DocumentsList';
import Chat from './components/Chat';
import DocumentUpload from './components/DocumentUpload';

const App: React.FC = () => {

  return (
    <div className='app'>
      <header className='app-header'>
        <h1>FARLAB Document RAG Chatbot</h1>
      </header>
      <div className='app-body'>
          <div className='sidebar'>
            <DocumentUpload />
          </div>
          <div className='main-content'>
            <Chat />
        </div>
      </div>
    </div>
  );
};

export default App
