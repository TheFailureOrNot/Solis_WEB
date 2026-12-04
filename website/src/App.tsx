import { useMemo, useState } from 'react'
import {
  ArrowDown,
  ArrowLeftRight,
  BookOpen,
  Check,
  Copy,
  Feather,
  Info,
  Languages,
  Sparkles,
  Volume2,
  X,
} from 'lucide-react'
import {
  explain,
  getLexicon,
  getStats,
  say,
  solisReferences,
  translate,
  type Direction,
  type Era,
} from './translator'

type View = 'translate' | 'lexicon' | 'guide'

const examples = [
  'The old guard walked through the dark valley.',
  'Because we survived, we remember.',
  'Do you hear me?',
  'I [[evid:direct]] saw [[case:acc]] the ship [[focus]].',
]

function App() {
  const [view, setView] = useState<View>('translate')
  const [era, setEra] = useState<Era>('modern')
  const [direction, setDirection] = useState<Direction>('english-to-solis')
  const [source, setSource] = useState('')
  const [showExplain, setShowExplain] = useState(false)
  const [showPronunciation, setShowPronunciation] = useState(false)
  const [copied, setCopied] = useState(false)
  const [actionError, setActionError] = useState('')

  const translation = useMemo(() => {
    if (!source) return { output: '', error: '', trace: [] as ReturnType<typeof explain>['trace'] }
    try {
      const output = translate(source, era, direction)
      const trace = showExplain ? explain(source, era, direction).trace : []
      return { output, error: '', trace }
    } catch (cause) {
      if (cause instanceof Error) return { output: '', error: cause.message, trace: [] }
      throw cause
    }
  }, [source, era, direction, showExplain])

  const solisText = direction === 'english-to-solis' ? translation.output : source
  const stats = useMemo(() => getStats(solisText), [solisText])
  const pronunciation = useMemo(() => {
    if (!solisText || !showPronunciation) return ''
    try {
      return say(solisText, era)
    } catch (cause) {
      if (cause instanceof Error) return cause.message
      throw cause
    }
  }, [solisText, era, showPronunciation])

  function switchDirection() {
    if (translation.output) setSource(translation.output)
    setDirection((current) => current === 'english-to-solis' ? 'solis-to-english' : 'english-to-solis')
    setShowExplain(false)
    setShowPronunciation(false)
  }

  async function copyOutput() {
    if (!translation.output) return
    setActionError('')
    try {
      await navigator.clipboard.writeText(translation.output)
      setCopied(true)
      window.setTimeout(() => setCopied(false), 1600)
    } catch (cause) {
      if (cause instanceof Error) setActionError(`Could not copy to clipboard: ${cause.message}`)
      else throw cause
    }
  }

  function reset() {
    setSource('')
    setShowExplain(false)
    setShowPronunciation(false)
    setActionError('')
  }

  const sourceLanguage = direction === 'english-to-solis' ? 'English' : `Solis · ${era === 'modern' ? 'Modern' : 'Old'}`
  const outputLanguage = direction === 'english-to-solis' ? `Solis · ${era === 'modern' ? 'Modern' : 'Old'}` : 'English'

  return (
    <div className="app-shell min-h-screen w-full">
      <header className="topbar">
        <a className="brand" href="#" onClick={() => setView('translate')} aria-label="Solis home">
          <span className="brand-mark"><span>✦</span></span>
          <span className="brand-name">solis<span className="brand-period">.</span></span>
          <span className="brand-divider" />
          <span className="brand-caption">LANGUAGE ARCHIVE</span>
        </a>
        <nav className="main-nav" aria-label="Main navigation">
          <button className={view === 'translate' ? 'nav-link active' : 'nav-link'} onClick={() => setView('translate')}>
            <Languages size={16} /> Translate
          </button>
          <button className={view === 'lexicon' ? 'nav-link active' : 'nav-link'} onClick={() => setView('lexicon')}>
            <BookOpen size={16} /> Lexicon
          </button>
          <button className={view === 'guide' ? 'nav-link active' : 'nav-link'} onClick={() => setView('guide')}>
            <Info size={16} /> Field guide
          </button>
        </nav>
        <div className="archive-status"><span className="status-dot" /> A living language</div>
      </header>

      <main className="page-content mx-auto w-full">
        {view === 'translate' ? (
          <>
            <section className="intro">
              <div className="eyebrow"><span className="eyebrow-line" /> A VOICE FROM ANOTHER WORLD</div>
              <h1>Words cross <em>worlds.</em></h1>
              <p>Translate between English and Solis — in the language's modern voice or its older form.</p>
            </section>

            <section className="translator" aria-label="Solis translator">
              <div className="translator-toolbar">
                <div className="direction-label"><span className="toolbar-icon"><Languages size={16} /></span> TRANSLATION</div>
                <div className="era-selector" role="group" aria-label="Solis era">
                  <button className={era === 'modern' ? 'era-option selected' : 'era-option'} onClick={() => { setEra('modern'); setShowExplain(false) }}>
                    Modern <span>NOW</span>
                  </button>
                  <button className={era === 'old' ? 'era-option selected' : 'era-option'} onClick={() => { setEra('old'); setShowExplain(false) }}>
                    Old <span>c. 1731</span>
                  </button>
                </div>
              </div>

              <div className="translation-grid">
                <div className="language-card source-card">
                  <div className="card-heading">
                    <div className="language-name"><span className="language-dot english-dot" />{sourceLanguage}</div>
                    <span className="card-caption">SOURCE</span>
                  </div>
                  <label htmlFor="source-text" className="sr-only">Text to translate</label>
                  <textarea
                    id="source-text"
                    value={source}
                    onChange={(event) => { setSource(event.target.value); setShowExplain(false); setShowPronunciation(false); setActionError('') }}
                    placeholder={direction === 'english-to-solis' ? 'Type or paste text here…' : 'Enter Solis text here…'}
                    spellCheck={false}
                    autoCapitalize="off"
                  />
                  <div className="card-footer source-footer">
                    <span>{source.length ? `${source.length} characters` : 'Ready when you are'}</span>
                    {source && <button className="quiet-button" onClick={reset} aria-label="Clear text"><X size={15} /> Clear</button>}
                  </div>
                </div>

                <button className="swap-button" onClick={switchDirection} aria-label="Swap translation direction" title="Swap direction">
                  <ArrowLeftRight size={18} />
                </button>

                <div className="language-card result-card">
                  <div className="card-heading">
                    <div className="language-name"><span className="language-dot solis-dot" />{outputLanguage}</div>
                    <span className="card-caption">TRANSLATION</span>
                  </div>
                  <div className={`translation-output ${translation.output ? 'has-output' : ''}`} aria-live="polite">
                    {translation.error ? <div className="error-message" role="alert">{translation.error}</div> : translation.output || <span className="output-placeholder">Your translation will appear here.</span>}
                  </div>
                  <div className="card-footer result-footer">
                    <span>{translation.output ? `${stats.words} ${stats.words === 1 ? 'word' : 'words'}` : 'Solis translator'}</span>
                    <div className="output-actions">
                      {translation.output && (
                        <>
                          <button className={showPronunciation ? 'icon-button selected' : 'icon-button'} onClick={() => setShowPronunciation((value) => !value)} aria-label="Show pronunciation" title="Show pronunciation"><Volume2 size={16} /></button>
                          <button className={showExplain ? 'icon-button selected' : 'icon-button'} onClick={() => setShowExplain((value) => !value)} aria-label="Explain translation" title="Explain translation"><Sparkles size={16} /></button>
                          <button className="copy-button" onClick={copyOutput} aria-label="Copy translation" title="Copy translation">{copied ? <Check size={15} /> : <Copy size={15} />}<span>{copied ? 'Copied' : 'Copy'}</span></button>
                        </>
                      )}
                    </div>
                  </div>
                </div>
              </div>

              {translation.error && <div className="error-strip"><Info size={15} /> Please review the translation error above.</div>}
              {actionError && <div className="error-strip" role="alert"><Info size={15} /> {actionError}</div>}

              {showPronunciation && pronunciation && (
                <div className="detail-panel pronunciation-panel">
                  <div className="detail-title"><Volume2 size={15} /> PRONUNCIATION <span>Stressed syllables appear in capitals</span></div>
                  <p>{pronunciation}</p>
                </div>
              )}
              {showExplain && translation.trace.length > 0 && (
                <div className="detail-panel explain-panel">
                  <div className="detail-title"><Sparkles size={15} /> HOW IT TRANSLATES <span>{translation.trace.length} steps</span></div>
                  <div className="trace-list">
                    {translation.trace.map(([from, to, note], index) => (
                      <div className="trace-row" key={`${index}-${from}`}>
                        <span className="trace-from">{from}</span><span className="trace-arrow">→</span>
                        <span className="trace-to">{to}</span><span className="trace-note">{note}</span>
                      </div>
                    ))}
                  </div>
                </div>
              )}
            </section>

            <section className="examples-section">
              <div className="examples-heading"><span>TRY A PHRASE</span><span className="examples-hint">Choose an example to translate</span></div>
              <div className="example-list">
                {examples.map((example) => {
                  const sourceExample = direction === 'english-to-solis' ? example : translate(example, era, 'english-to-solis')
                  return (
                    <button key={example} className="example-chip" onClick={() => { setSource(sourceExample); setShowExplain(false); setShowPronunciation(false) }}>
                      <span>{sourceExample}</span><ArrowDown size={13} />
                    </button>
                  )
                })}
              </div>
            </section>

            <div className="translation-note">
              <Feather size={15} />
              <span>Everything stays in your browser. Your words are never sent anywhere.</span>
              <span className="note-divider" />
              <span>{stats.words ? `Avg. ${stats.avg.toFixed(1)} letters · longest ${stats.max}` : 'Exact, reversible translation'}</span>
            </div>
          </>
        ) : view === 'lexicon' ? (
          <LexiconView />
        ) : (
          <GuideView />
        )}
      </main>

      <footer className="site-footer">
        <div className="footer-inner">
          <span>THE SOLIS LANGUAGE ARCHIVE</span>
          <span>Built for every voice that carries the story.</span>
          <button onClick={() => setView('translate')}>Back to translation <ArrowLeftRight size={14} /></button>
        </div>
      </footer>
    </div>
  )
}

function LexiconView() {
  const rows = useMemo(() => getLexicon(), [])
  const rootRows = Object.entries(solisReferences.roots).sort(([a], [b]) => a.localeCompare(b))

  return (
    <section className="library-page">
      <div className="eyebrow"><span className="eyebrow-line" /> THE WORDS THAT BUILT A WORLD</div>
      <h1>The <em>lexicon.</em></h1>
      <p className="page-lede">Every inherited word, root compound, number, and fusion in the Modern Solis dictionary.</p>
      <div className="library-count"><BookOpen size={16} /> {rows.length.toLocaleString()} entries <span>·</span> {rootRows.length} ancient roots</div>
      <div className="lexicon-table-wrap">
        <table className="lexicon-table">
          <thead><tr><th>ENGLISH</th><th>SOLIS · MODERN</th><th>FORMATION</th></tr></thead>
          <tbody>{rows.map((row) => (
            <tr key={row.english}>
              <td>{row.english}</td>
              <td className="solis-word">{row.solis}</td>
              <td>{row.note || <span className="table-dash">—</span>}</td>
            </tr>
          ))}</tbody>
        </table>
      </div>
      <div className="roots-section">
        <div className="eyebrow"><span className="eyebrow-line" /> OLDER THAN THE WORDS</div>
        <h2>Root <em>stones.</em></h2>
        <p className="page-lede">Ancient roots combine to form the heavy, inherited vocabulary of Solis.</p>
        <div className="roots-grid">{rootRows.map(([root, meaning]) => (
          <div className="root-card" key={root}><span>{root}</span><p>{meaning}</p></div>
        ))}</div>
      </div>
    </section>
  )
}

function GuideView() {
  const markers = [
    ['[[evid:direct]]', 'I witnessed it firsthand.'],
    ['[[modal:necessary]]', 'It was necessary.'],
    ['[[case:acc]]', 'Marks the object of an action.'],
    ['[[focus]]', 'Highlights new or important information.'],
    ['[[aspect:iterative]]', 'The action happened repeatedly.'],
    ['[[pron:we.inclusive]]', '“We,” including the listener.'],
    ['[[deixis:proximal]]', 'Close to the speaker.'],
  ]

  return (
    <section className="guide-page">
      <div className="eyebrow"><span className="eyebrow-line" /> A FIELD GUIDE TO SPEAKING SOLIS</div>
      <h1>More than <em>translation.</em></h1>
      <p className="page-lede">Solis carries its history in its sounds. A few small rules make it easier to read, speak, and write.</p>
      <div className="guide-panels">
        <article className="guide-card">
          <span className="guide-index">01 / SOUND</span>
          <h2>A language with a <em>strike.</em></h2>
          <p>Modern Solis shifts English sounds and closes plain words with a binding suffix that ends in a hard stop. In a title, the capital moves to the final letter: <span className="inline-solis">The → thaR</span>.</p>
          <div className="sound-grid">
            <div><span>VOWELS</span><strong>a · e · i · o · u</strong><small>ah · eh · ee · oh · oo</small></div>
            <div><span>STRESS</span><strong>val-KOR-ak</strong><small>Stress the binding syllable</small></div>
          </div>
        </article>
        <article className="guide-card">
          <span className="guide-index">02 / TWO ERAS</span>
          <h2>One language, <em>two voices.</em></h2>
          <p>Modern Solis is the living descendant. Old Solis is its ancestral register, with inherited roots, distinct sounds, and first-letter capitalization. Switch eras above the translator.</p>
          <div className="era-note"><span>MODERN</span><span>OLD · c. 1731</span></div>
        </article>
        <article className="guide-card guide-card-wide">
          <span className="guide-index">03 / GRAMMATICAL OPERATORS</span>
          <h2>Say what English <em>leaves unsaid.</em></h2>
          <p>Explicit tags add meaning that plain English does not carry. They are reversible: write a tag in double brackets, and the translator preserves it as a Solis marker.</p>
          <div className="operator-list">{markers.map(([tag, description]) => (
            <div className="operator-row" key={tag}><code>{tag}</code><span>{description}</span></div>
          ))}</div>
          <div className="guide-callout"><Info size={16} /><span>Every supported tag is preserved exactly in both registers. Unknown tags are reported, never silently dropped.</span></div>
        </article>
      </div>
    </section>
  )
}

export default App
