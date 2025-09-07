document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("uploadForm");
  const wavesurfer = WaveSurfer.create({
    container: "#waveform",
    waveColor: "#A0A0A0",
    progressColor: "#333",
    height: 100
  });

  form.addEventListener("submit", async e => {
    e.preventDefault();
    const fileInput = document.getElementById("audioFile");
    const searchWords = document.getElementById("searchWords").value;
    const formData = new FormData();
    formData.append("audioFile", fileInput.files[0]);
    formData.append("searchWords", searchWords);

    // mostra waveform
    const objectUrl = URL.createObjectURL(fileInput.files[0]);
    wavesurfer.load(objectUrl);

    wavesurfer.on("ready", () => {
      console.log(`Durata: ${wavesurfer.getDuration().toFixed(2)} s`);
    });

    // chiama l’API Flask esterna (configurata in netlify.toml)
    const resp = await fetch("/upload", {
      method: "POST",
      body: formData
    });
    const data = await resp.json();

    const resultsBox = document.getElementById("resultsBox");
    if (!data.length) {
      resultsBox.textContent = "Nessun termine trovato.";
    } else {
      resultsBox.textContent = data
        .map(item =>
          `${item.word} → start: ${item.start.toFixed(2)}s, end: ${item.end.toFixed(2)}s`
        )
        .join("\n");
    }
  });
});
