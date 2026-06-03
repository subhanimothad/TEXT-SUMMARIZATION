const summarizeButton = document.getElementById("summarizeButton");
const inputText = document.getElementById("inputText");
const promptText = document.getElementById("promptText");
const summaryOutput = document.getElementById("summaryOutput");
const extractiveOutput = document.getElementById("extractiveOutput");
const promptOutput = document.getElementById("promptOutput");
const errorMessage = document.getElementById("errorMessage");

summarizeButton.addEventListener("click", async () => {
  errorMessage.textContent = "";
  summaryOutput.textContent = "Summarizing...";
  extractiveOutput.textContent = "Generating extractive summary...";
  promptOutput.textContent = "Preparing prompt...";

  const text = inputText.value.trim();
  const prompt = promptText.value.trim();
  if (!text) {
    errorMessage.textContent = "Please enter text to summarize.";
    summaryOutput.textContent = "Your summary will appear here.";
    extractiveOutput.textContent = "A quick extractive summary generated with scikit-learn.";
    promptOutput.textContent = "A prompt will display here once you summarize.";
    return;
  }

  try {
    const response = await fetch("/summarize", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text, prompt }),
    });

    const data = await response.json();
    if (!response.ok) {
      throw new Error(data.error || "Failed to summarize text.");
    }

    promptOutput.textContent = data.prompt;
    summaryOutput.textContent = data.summary;
    extractiveOutput.textContent = data.extractive;
  } catch (error) {
    errorMessage.textContent = error.message;
    summaryOutput.textContent = "";
    extractiveOutput.textContent = "";
    promptOutput.textContent = "";
  }
});
