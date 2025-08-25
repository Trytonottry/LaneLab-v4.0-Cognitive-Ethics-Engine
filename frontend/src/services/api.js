export const generateDilemma = async (theme) => {
  const res = await fetch('/api/dilemma/generate', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ theme })
  });
  return await res.json();
};