class AudioAnalyzer:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("🎧 Analizzatore Audio Call Center - Locale")
        self.root.geometry("900x700")
        
        # Variabili
        self.model = None
        self.audio_file = None
        self.transcription = None
        
        self.setup_ui()
        self.load_whisper_model()
        
    def setup_ui(self):
        # Header
        header_frame = tk.Frame(self.root, bg="#2c3e50", height=80)
        header_frame.pack(fill="x")
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(header_frame, text="🎧 Analizzatore Audio Call Center", 
                              font=("Arial", 18, "bold"), fg="white", bg="#2c3e50")
        title_label.pack(pady=25)
        
        # Main frame
        main_frame = tk.Frame(self.root, padx=20, pady=20)
        main_frame.pack(fill="both", expand=True)
        
        # File selection
        file_frame = tk.LabelFrame(main_frame, text="📁 Carica File Audio", 
                                  font=("Arial", 14, "bold"), padx=10, pady=10)
        file_frame.pack(fill="x", pady=(0, 20))
        
        tk.Button(file_frame, text="📂 Seleziona File Audio", command=self.load_file,
                 bg="#3498db", fg="white", font=("Arial", 12, "bold"), 
                 pady=8, padx=20).pack(pady=15)
        
        self.file_label = tk.Label(file_frame, text="Nessun file selezionato", 
                                  fg="gray", font=("Arial", 11))
        self.file_label.pack(pady=(0, 10))
        
        # Search section
        search_frame = tk.LabelFrame(main_frame, text="🔍 Ricerca Parole", 
                                   font=("Arial", 14, "bold"), padx=10, pady=10)
        search_frame.pack(fill="x", pady=(0, 20))
        
        tk.Label(search_frame, text="Inserisci parole separate da '; ':", 
                font=("Arial", 12)).pack(anchor="w", padx=10, pady=(15, 8))
        
        self.search_entry = tk.Entry(search_frame, font=("Arial", 12), width=70)
        self.search_entry.pack(padx=10, pady=(0, 15), ipady=5)
        self.search_entry.insert(0, "problema; rimborso; manager; risoluzione; cliente")
        
        # Buttons frame
        button_frame = tk.Frame(search_frame)
        button_frame.pack(pady=15)
        
        self.analyze_btn = tk.Button(button_frame, text="🔍 Analizza e Cerca", 
                                   command=self.analyze_audio,bg="#27ae60", fg="white", font=("Arial", 12, "bold"), 
                                   padx=25, pady=10, state="disabled")
        self.analyze_btn.pack(side="left", padx=10)
        
        self.transcribe_btn = tk.Button(button_frame, text="📝 Solo Trascrizione", 
                                      command=self.transcribe_only,
                                      bg="#f39c12", fg="white", font=("Arial", 12, "bold"), 
                                      padx=25, pady=10, state="disabled")
        self.transcribe_btn.pack(side="left", padx=10)
        
        # Progress and status
        progress_frame = tk.Frame(main_frame)
        progress_frame.pack(fill="x", pady=(0, 15))
        
        self.progress = ttk.Progressbar(progress_frame, mode='indeterminate')
        self.progress.pack(fill="x", pady=(0, 8))
        
        self.status_label = tk.Label(progress_frame, text="Caricamento in corso...", 
                                   fg="orange", font=("Arial", 11, "bold"))
        self.status_label.pack()
        
        # Results
        results_frame = tk.LabelFrame(main_frame, text="📋 Risultati", 
                                    font=("Arial", 14, "bold"), padx=10, pady=10)
        results_frame.pack(fill="both", expand=True)
        
        # Text widget with scrollbar
        text_frame = tk.Frame(results_frame)
        text_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        self.results_text = tk.Text(text_frame, font=("Monaco", 11), wrap="word",
                                   bg="#f8f9fa", relief="flat", padx=10, pady=10)
        scrollbar = tk.Scrollbar(text_frame, orient="vertical", command=self.results_text.yview)
        self.results_text.configure(yscrollcommand=scrollbar.set)
        
        self.results_text.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Messaggio iniziale
        self.results_text.insert(tk.END, "👋 Benvenuto nell'Analizzatore Audio!\n\n")
        self.results_text.insert(tk.END, "📋 ISTRUZIONI:\n")
        self.results_text.insert(tk.END, "1. Carica un file audio (.wav, .mp3, .m4a, .flac)\n")
        self.results_text.insert(tk.END, "2. Inserisci le parole da cercare separate da '; '\n")
        self.results_text.insert(tk.END, "3. Clicca 'Analizza e Cerca' per trovare le parole\n")
        self.results_text.insert(tk.END, "4. Oppure 'Solo Trascrizione' per il testo completo\n\n")
        self.results_text.insert(tk.END,"⚡ The system is completely offline and private!\n") def load_whisper_model(self): """Load Whisper model in the background""" def load_model(): try: self.root.after(0, lambda: self.status_label.config( text="Downloading Whisper model (first time only)...", fg="orange")) # Use base model (good speed/accuracy trade-off) self.model = whisper.load_model("base") self.root.after(0, lambda: self.status_label.config( text="✅ Model loaded - Ready to use!", fg="green")) except Exception as e: error_msg = f"❌ Error loading model: {str(e)}" self.root.after(0, lambda: self.status_label.config(text=error_msg, fg="red")) print(f"Whisper Error: {e}") threading.Thread(target=load_model, daemon=True).start() def load_file(self): file_path = filedialog.askopenfilename( title="Select audio file", filetypes=[ ("Audio File", "*.wav *.mp3 *.m4a *.flac *.aac"), ("WAV files", "*.wav"), ("MP3 files", "*.mp3"), ("All files", "*.*") ] ) if file_path: self.audio_file = file_path filename = os.path.basename(file_path) file_size = os.path.getsize(file_path) / (1024 * 1024) # MB self.file_label.config( text=f"📁 {filename} ({file_size:.1f} MB)", fg="black", font=("Arial", 11, "bold") ) if self.model: self.analyze_btn.config(state="normal") self.transcribe_btn.config(state="normal") self.status_label.config(text="✅ File uploaded - Ready for analysis!", fg="green") def preprocess_audio(self, file_path): """Preprocess audio for Whisper""" try: self.root.after(0, lambda: self.status_label.config( text="🔄 Preprocessing audio...", fg="orange")) # Load audio audio = AudioSegment.from_file(file_path) # Optimize for Whisper: mono, 16kHz audio = audio.set_channels(1).set_frame_rate(16000) # Normalize audio volume = audio.normalize() # Temporarily save temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".wav")
            audio.export(temp_file.name, format="wav")
            
            return temp_file.name
            
        except Exception as e:
            raise Exception(f"Errore preprocessing: {str(e)}")
            
    def transcribe_audio(self, file_path):
        """Trascrivi audio con Whisper"""
        try:
            self.root.after(0, lambda: self.status_label.config(
                text="🎤 Trascrivendo audio...", fg="orange"))
            
            # Preprocessa
            processed_file = self.preprocess_audio(file_path)
            
            # Trascrivi con word timestamps
            result = self.model.transcribe(
                processed_file, 
                language="it",
                word_timestamps=True,
                verbose=False
            )
            
            # Pulisci file temporaneo
            try:
                os.unlink(processed_file)
            except:
                pass
                
            return result
            
        except Exception as e:
            raise Exception(f"Errore trascrizione: {str(e)}")
            
    def analyze_audio(self):
        if not self.audio_file or not self.model:
            messagebox.showerror("Errore", 
                "Seleziona un file audio e attendi il caricamento del modello!")
            return
            
        search_words = self.search_entry.get().strip()
        if not search_words:
            messagebox.showerror("Errore", "Inserisci almeno una parola da cercare!")
            return
            
        # Avvia analisi
        threading.Thread(target=self._analyze_worker, args=(search_words,), daemon=True).start()
        
    def _analyze_worker(self, search_words):
        try:
            # UI updates
            self.root.after(0, lambda: self.progress.start())
            self.root.after(0, lambda: self.analyze_btn.config(state="disabled"))
            self.root.after(0, lambda: self.transcribe_btn.config(state="disabled"))
            
            # Trascrivi
            result = self.transcribe_audio(self.audio_file)
            self.transcription = result
            
            # Cerca parole
            self.root.after(0, lambda: self.status_label.config(
                text="🔍 Cercando parole...", fg="orange"))
            
            words_to_search = [w.strip().lower() for w in search_words.split(';') if w.strip()]
            findings = self.search_words_in_transcription(result, words_to_search)
            
            # Mostra risultati
            self.root.after(0, lambda: self.show_search_results(findings, words_to_search))
            
        except Exception as e:
            error_msg = f"Errore durante l'analisi: {str(e)}"
            self.root.after(0, lambda: messagebox.showerror("Errore", error_msg))
            print(f"Errore completo: {e}")
        finally:
            self.root.after(0, lambda: self.progress.stop())
            self.root.after(0, lambda: self.status_label.config(
                text="✅ Analisi completata!", fg="green"))
            self.root.after(0, lambda: self.analyze_btn.config(state="normal"))
            self.root.after(0, lambda: self.transcribe_btn.config(state="normal"))
            
    def transcribe_only(self):
        if not self.audio_file or not self.model:
            messagebox.showerror("Errore", 
                "Seleziona un file audio e attendi il caricamento del modello!")
            return
            
        threading.Thread(target=self._transcribe_worker, daemon=True).start()
        
    def _transcribe_worker(self):
        try:
            self.root.after(0, lambda: self.progress.start())
            self.root.after(0, lambda: self.transcribe_btn.config(state="disabled"))
            self.root.after(0, lambda: self.analyze_btn.config(state="disabled"))
            
            result = self.transcribe_audio(self.audio_file)
            self.transcription = result
            
            self.root.after(0, lambda: self.show_full_transcription(result))
            
        except Exception as e:
            error_msg = f"Errore durante la trascrizione: {str(e)}"
            self.root.after(0, lambda: messagebox.showerror("Errore", error_msg))
        finally:
            self.root.after(0, lambda: self.progress.stop())
            self.root.after(0, lambda: self.status_label.config(
                text="✅ Trascrizione completata!", fg="green"))
            self.root.after(0, lambda: self.transcribe_btn.config(state="normal"))
            self.root.after(0, lambda: self.analyze_btn.config(state="normal"))
            
    def search_words_in_transcription(self, result, search_words):
        findings = []
        
        # Cerca nei segmenti
        for segment in result['segments']:
            segment_text = segment['text'].lower()
            
            # Cerca ogni parola
            for search_word in search_words:
                if search_word in segment_text:
                    # Cerca word-level timestamps se disponibili
                    if 'words' in segment:
                        for word_info in segment['words']:
                            word = word_info['word'].lower().strip()
                            if search_word in word or word in search_word:
                                findings.append({
                                    'search_word': search_word,
                                    'found_word': word_info['word'],
                                    'time':word_info.get('start', segment['start']),
                                    'context': segment['text'].strip(),
                                    'confidence': word_info.get('probability', 0.9)
                                })
                    else:
                        # Fallback ai segment timestamps
                        findings.append({
                            'search_word': search_word,
                            'found_word': search_word,
                            'time': segment['start'],
                            'context': segment['text'].strip(),
                            'confidence': 0.8
                        })
        
        return sorted(findings, key=lambda x: x['time'])
        
    def show_search_results(self, findings, search_words):
        self.results_text.delete(1.0, tk.END)
        
        # Header
        self.results_text.insert(tk.END, "🎯 RISULTATI RICERCA\n", "header")
        self.results_text.insert(tk.END, "=" * 80 + "\n\n")
        
        if not findings:
            self.results_text.insert(tk.END, "❌ Nessuna delle parole cercate è stata trovata.\n\n")
            self.results_text.insert(tk.END, f"🔍 Parole cercate: {', '.join(search_words)}\n\n")
            self.results_text.insert(tk.END, "💡 Suggerimenti:\n")
            self.results_text.insert(tk.END, "• Prova con sinonimi o varianti delle parole\n")
            self.results_text.insert(tk.END, "• Controlla che l'audio sia in italiano\n")
            self.results_text.insert(tk.END, "• Usa 'Solo Trascrizione' per vedere tutto il testo\n")
            return
            
        # Statistiche
        self.results_text.insert(tk.END, f"✅ Trovate {len(findings)} occorrenze\n")
        self.results_text.insert(tk.END, f"🔍 Parole cercate: {', '.join(search_words)}\n\n")
        
        # Risultati
        for i, finding in enumerate(findings, 1):
            minutes = int(finding['time'] // 60)
            seconds = int(finding['time'] % 60)
            confidence = finding.get('confidence', 0.8) * 100
            
            self.results_text.insert(tk.END, f"🎯 RISULTATO #{i}\n", "result_header")
            self.results_text.insert(tk.END, f"   📝 Parola trovata: ", "label")
            self.results_text.insert(tk.END, f"'{finding['found_word']}'\n", "highlight")
            self.results_text.insert(tk.END, f"   🔍 Cercavi: '{finding['search_word']}'\n")
            self.results_text.insert(tk.END, f"   ⏰ Timestamp: {minutes:02d}:{seconds:02d}\n")
            self.results_text.insert(tk.END, f"   📊 Confidenza: {confidence:.0f}%\n")
            self.results_text.insert(tk.END, f"   💬 Contesto: {finding['context']}\n")
            self.results_text.insert(tk.END, "\n" + "-" * 60 + "\n\n")
            
        # Configura stili
        self.results_text.tag_configure("header", font=("Arial", 14, "bold"), foreground="#2c3e50")
        self.results_text.tag_configure("result_header", font=("Arial", 12, "bold"), foreground="#27ae60")
        self.results_text.tag_configure("highlight", background="#ffeb3b", foreground="#d32f2f", font=("Monaco", 11, "bold"))
        self.results_text.tag_configure("label", font=("Arial", 11, "bold"))
        
    def show_full_transcription(self, result):
        self.results_text.delete(1.0, tk.END)
        
        self.results_text.insert(tk.END, "📝 TRASCRIZIONE COMPLETA\n", "header")
        self.results_text.insert(tk.END, "=" * 80 + "\n\n")
        
        total_duration = result.get('segments', [{}])[-1].get('end', 0) if result.get('segments') else 0
        total_minutes = int(total_duration // 60)
        total_seconds = int(total_duration % 60)
        
        self.results_text.insert(tk.END, f"⏱️  Durata totale: {total_minutes:02d}:{total_seconds:02d}\n")
        self.results_text.insert(tk.END, f"📊 Segmenti: {len(result.get('segments', []))}\n\n")
        
        for i, segment in enumerate(result.get('segments', []), 1):
            start_time = segment['start']
            end_time = segment.get('end', start_time + 5)
            
            start_minutes = int(start_time // 60)
            start_seconds = int(start_time % 60)
            end_minutes = int(end_time // 60)
            end_seconds = int(end_time % 60)
            
            self.results_text.insert(tk.END, f"[{start_minutes:02d}:{start_seconds:02d} - {end_minutes:02d}:{end_seconds:02d}] ", "timestamp")
            self.results_text.insert(tk.END, f"{segment['text'].strip()}\n\n")
            
        # Stili
        self.results_text.tag_configure("header", font=("Arial", 14, "bold"), foreground="#2c3e50")
        self.results_text.tag_configure("timestamp", font=("Monaco", 10, "bold"), foreground="#3498db")

if __name__ == "__main__":
    try:
        app = AudioAnalyzer()
        app.root.mainloop()
    except Exception as e:
        print(f"Errore avvio applicazione: {e}")
        input("Premi Enter per chiudere...")"\n" + "-" * 60 + "\n\n")
            
        # Configura stili
        self.results_text.tag_configure("header", font=("Arial", 14, "bold"), foreground="#2c3e50")
        self.results_text.tag_configure("result_header", font=("Arial", 12, "bold"), foreground="#27ae60")
        self.results_text.tag_configure("highlight", background="#ffeb3b", foreground="#d32f2f", font=("Monaco", 11, "bold"))
        self.results_text.tag_configure("label", font=("Arial", 11, "bold"))
        
    def show_full_transcription(self, result):
        self.results_text.delete(1.0, tk.END)
        
        self.results_text.insert(tk.END, "📝 TRASCRIZIONE COMPLETA\n", "header")
        self.results_text.insert(tk.END, "=" * 80 + "\n\n")
        
        total_duration = result.get('segments', [{}])[-1].get('end', 0) if result.get('segments') else 0
        total_minutes = int(total_duration // 60)
        total_seconds = int(total_duration % 60)
        
        self.results_text.insert(tk.END, f"⏱️  Durata totale: {total_minutes:02d}:{total_seconds:02d}\n")
        self.results_text.insert(tk.END, f"📊 Segmenti: {len(result.get('segments', []))}\n\n")
        
        for i, segment in enumerate(result.get('segments', []), 1):
            start_time = segment['start']
            end_time = segment.get('end', start_time + 5)
            
            start_minutes = int(start_time // 60)
            start_seconds = int(start_time % 60)
            end_minutes = int(end_time // 60)
            end_seconds = int(end_time % 60)
            
            self.results_text.insert(tk.END, f"[{start_minutes:02d}:{start_seconds:02d} - {end_minutes:02d}:{end_seconds:02d}] ", "timestamp")
            self.results_text.insert(tk.END, f"{segment['text'].strip()}\n\n")
            
        # Stili
        self.results_text.tag_configure("header", font=("Arial", 14, "bold"), foreground="#2c3e50")
        self.results_text.tag_configure("timestamp", font=("Monaco", 10, "bold"), foreground="#3498db")

if __name__ == "__main__":
    try:
        app = AudioAnalyzer()
        app.root.mainloop()
    except Exception as e:
        print(f"Errore avvio applicazione: {e}")
        input("Premi Enter per chiudere...")"\n" + "-" * 60 + "\n\n")
            
        # Configura stili
        self.results_text.tag_configure("header", font=("Arial", 14, "bold"), foreground="#2c3e50")
        self.results_text.tag_configure("result_header", font=("Arial", 12, "bold"), foreground="#27ae60")
        self.results_text.tag_configure("highlight", background="#ffeb3b", foreground="#d32f2f", font=("Monaco", 11, "bold"))
        self.results_text.tag_configure("label", font=("Arial", 11, "bold"))
        
    def show_full_transcription(self, result):
        self.results_text.delete(1.0, tk.END)
        
        self.results_text.insert(tk.END, "📝 TRASCRIZIONE COMPLETA\n", "header")
        self.results_text.insert(tk.END, "=" * 80 + "\n\n")
        
        total_duration = result.get('segments', [{}])[-1].get('end', 0) if result.get('segments') else 0
        total_minutes = int(total_duration // 60)
        total_seconds = int(total_duration % 60)
        
        self.results_text.insert(tk.END, f"⏱️  Durata totale: {total_minutes:02d}:{total_seconds:02d}\n")
        self.results_text.insert(tk.END, f"📊 Segmenti: {len(result.get('segments', []))}\n\n")
        
        for i, segment in enumerate(result.get('segments', []), 1):
            start_time = segment['start']
            end_time = segment.get('end', start_time + 5)
            
            start_minutes = int(start_time // 60)
            start_seconds = int(start_time % 60)
            end_minutes = int(end_time // 60)
            end_seconds = int(end_time % 60)
            
            self.results_text.insert(tk.END, f"[{start_minutes:02d}:{start_seconds:02d} - {end_minutes:02d}:{end_seconds:02d}] ", "timestamp")
            self.results_text.insert(tk.END, f"{segment['text'].strip()}\n\n")
            
        # Stili
        self.results_text.tag_configure("header", font=("Arial", 14, "bold"), foreground="#2c3e50")
        self.results_text.tag_configure("timestamp", font=("Monaco", 10, "bold"), foreground="#3498db")

if __name__ == "__main__":
    try:
        app = AudioAnalyzer()
        app.root.mainloop()
    except Exception as e:
        print(f"Errore avvio applicazione: {e}")
        input("Premi Enter per chiudere...")"bold"), foreground="#27ae60")
        self.results_text.tag_configure("highlight", background="#ffeb3b", foreground="#d32f2f", font=("Monaco", 11, "bold"))
        self.results_text.tag_configure("label", font=("Arial", 11, "bold"))
        
    def show_full_transcription(self, result):
        self.results_text.delete(1.0, tk.END)
        
        self.results_text.insert(tk.END, "📝 TRASCRIZIONE COMPLETA\n", "header")
        self.results_text.insert(tk.END, "=" * 80 + "\n\n")
        
        total_duration = result.get('segments', [{}])[-1].get('end', 0) if result.get('segments') else 0
        total_minutes = int(total_duration // 60)
        total_seconds = int(total_duration % 60)
        
        self.results_text.insert(tk.END, f"⏱️  Durata totale: {total_minutes:02d}:{total_seconds:02d}\n")
        self.results_text.insert(tk.END, f"📊 Segmenti: {len(result.get('segments', []))}\n\n")
        
        for i, segment in enumerate(result.get('segments', []), 1):
            start_time = segment['start']
            end_time = segment.get('end', start_time + 5)
            
            start_minutes = int(start_time // 60)
            start_seconds = int(start_time % 60)
            end_minutes = int(end_time // 60)
            end_seconds = int(end_time % 60)
            
            self.results_text.insert(tk.END, f"[{start_minutes:02d}:{start_seconds:02d} - {end_minutes:02d}:{end_seconds:02d}] ", "timestamp")
            self.results_text.insert(tk.END, f"{segment['text'].strip()}\n\n")
            
        # Stili
        self.results_text.tag_configure("header", font=("Arial", 14, "bold"), foreground="#2c3e50")
        self.results_text.tag_configure("timestamp", font=("Monaco", 10, "bold"), foreground="#3498db")

if __name__ == "__main__":
    try:
        app = AudioAnalyzer()
        app.root.mainloop()
    except Exception as e:
        print(f"Errore avvio applicazione: {e}")
        input("Premi Enter per chiudere...")"bold"), foreground="#27ae60")
        self.results_text.tag_configure("highlight", background="#ffeb3b", foreground="#d32f2f", font=("Monaco", 11, "bold"))
        self.results_text.tag_configure("label", font=("Arial", 11, "bold"))
        
    def show_full_transcription(self, result):
        self.results_text.delete(1.0, tk.END)
        
        self.results_text.insert(tk.END, "📝 TRASCRIZIONE COMPLETA\n", "header")
        self.results_text.insert(tk.END, "=" * 80 + "\n\n")
        
        total_duration = result.get('segments', [{}])[-1].get('end', 0) if result.get('segments') else 0
        total_minutes = int(total_duration // 60)
        total_seconds = int(total_duration % 60)
        
        self.results_text.insert(tk.END, f"⏱️  Durata totale: {total_minutes:02d}:{total_seconds:02d}\n")
        self.results_text.insert(tk.END, f"📊 Segmenti: {len(result.get('segments', []))}\n\n")
        
        for i, segment in enumerate(result.get('segments', []), 1):
            start_time = segment['start']
            end_time = segment.get('end', start_time + 5)
            
            start_minutes = int(start_time // 60)
            start_seconds = int(start_time % 60)
            end_minutes = int(end_time // 60)
            end_seconds = int(end_time % 60)
            
            self.results_text.insert(tk.END, f"[{start_minutes:02d}:{start_seconds:02d} - {end_minutes:02d}:{end_seconds:02d}] ", "timestamp")
            self.results_text.insert(tk.END, f"{segment['text'].strip()}\n\n")
            
        # Stili
        self.results_text.tag_configure("header", font=("Arial", 14, "bold"), foreground="#2c3e50")
        self.results_text.tag_configure("timestamp", font=("Monaco", 10, "bold"), foreground="#3498db")

if __name__ == "__main__":
    try:
        app = AudioAnalyzer()
        app.root.mainloop()
    except Exception as e:
        print(f"Errore avvio applicazione: {e}")
        input("Premi Enter per chiudere...")get('segments', [{}])[-1].get('end', 0) if result.get('segments') else 0
        total_minutes = int(total_duration // 60)
        total_seconds = int(total_duration % 60)
        
        self.results_text.insert(tk.END, f"⏱️  Durata totale: {total_minutes:02d}:{total_seconds:02d}\n")
        self.results_text.insert(tk.END, f"📊 Segmenti: {len(result.get('segments', []))}\n\n")
        
        for i, segment in enumerate(result.get('segments', []), 1):
            start_time = segment['start']
            end_time = segment.get('end', start_time + 5)
            
            start_minutes = int(start_time // 60)
            start_seconds = int(start_time % 60)
            end_minutes = int(end_time // 60)
            end_seconds = int(end_time % 60)
            
            self.results_text.insert(tk.END, f"[{start_minutes:02d}:{start_seconds:02d} - {end_minutes:02d}:{end_seconds:02d}] ", "timestamp")
            self.results_text.insert(tk.END, f"{segment['text'].strip()}\n\n")
            
        # Stili
        self.results_text.tag_configure("header", font=("Arial", 14, "bold"), foreground="#2c3e50")
        self.results_text.tag_configure("timestamp", font=("Monaco", 10, "bold"), foreground="#3498db")

if __name__ == "__main__":
    try:
        app = AudioAnalyzer()
        app.root.mainloop()
    except Exception as e:
        print(f"Errore avvio applicazione: {e}")
        input("Premi Enter per chiudere...")get('segments', [{}])[-1].get('end', 0) if result.get('segments') else 0
        total_minutes = int(total_duration // 60)
        total_seconds = int(total_duration % 60)
        
        self.results_text.insert(tk.END, f"⏱️  Durata totale: {total_minutes:02d}:{total_seconds:02d}\n")
        self.results_text.insert(tk.END, f"📊 Segmenti: {len(result.get('segments', []))}\n\n")
        
        for i, segment in enumerate(result.get('segments', []), 1):
            start_time = segment['start']
            end_time = segment.get('end', start_time + 5)
            
            start_minutes = int(start_time // 60)
            start_seconds = int(start_time % 60)
            end_minutes = int(end_time // 60)
            end_seconds = int(end_time % 60)
            
            self.results_text.insert(tk.END, f"[{start_minutes:02d}:{start_seconds:02d} - {end_minutes:02d}:{end_seconds:02d}] ", "timestamp")
            self.results_text.insert(tk.END, f"{segment['text'].strip()}\n\n")
            
        # Stili
        self.results_text.tag_configure("header", font=("Arial", 14, "bold"), foreground="#2c3e50")
        self.results_text.tag_configure("timestamp", font=("Monaco", 10, "bold"), foreground="#3498db")

if __name__ == "__main__":
    try:
        app = AudioAnalyzer()
        app.root.mainloop()
    except Exception as e:
        print(f"Errore avvio applicazione: {e}")
        input("Premi Enter per chiudere...")tag_configure("timestamp", font=("Monaco", 10, "bold"), foreground="#3498db")

if __name__ == "__main__":
    try:
        app = AudioAnalyzer()
        app.root.mainloop()
    except Exception as e:
        print(f"Errore avvio applicazione: {e}")
        input("Premi Enter per chiudere...")tag_configure("timestamp", font=("Monaco", 10, "bold"), foreground="#3498db")

if __name__ == "__main__":
    try:
        app = AudioAnalyzer()
        app.root.mainloop()
    except Exception as e:
        print(f"Errore avvio applicazione: {e}")
        input("Premi Enter per chiudere...")

🎯 THIS IS THE COMPLETE AND DEFINITIVE CODE!

Copy it all
(from the beginning
import whisper
until the end) and save it as
audio_analyzer.py
