import { data } from './solis-data.ts'

type TraceEntry = readonly [source: string, result: string, explanation: string]
type TranslationResult = { result: string; trace: TraceEntry[] }
type WordStats = { words: number; avg: number; max: number }
type LexiconRow = { english: string; solis: string; note: string }

type AnalysisNode =
  | { kind: 'leaf'; stem: string }
  | { kind: 'suf'; key: string; child: AnalysisNode }
  | { kind: 'pre'; key: string; child: AnalysisNode }

type ParseTree =
  | { kind: 'lex'; word: string }
  | { kind: 'plain'; word: string; coreLength: number }
  | { kind: 'suf'; key: string; tail: string; child: ParseTree }
  | { kind: 'pre'; key: string; prefix: string; child: ParseTree }

type ParsedWord = { english: string; tree: ParseTree }
type SuffixRow = readonly [key: string, gloss: string, back: string, front: string]
type PrefixRow = readonly [english: string, gloss: string, solis: string]

const VOWELS = new Set<string>(data.VOWELS)
const BACK_VOWELS = new Set<string>(data.BACK_V)
const STOPS: string = data.STOPS
const DIGRAPHS = new Set<string>(data.DIGRAPHS)
const suffixes = data.SUFFIXES as readonly SuffixRow[]
const prefixes = data.PREFIXES as readonly PrefixRow[]
const suffixOrder: readonly string[] = data.SUFFIX_ORDER
const heuristicKeys = new Set<string>(data.HEURISTIC_KEYS)
const doublingStems = new Set<string>(data.DOUBLING_STEMS)
const functionWords = new Set<string>(data.FUNCTION_WORDS)
const doNotSplit = new Set<string>(data.DO_NOT_SPLIT)
const knownExtra = new Set<string>(data._KNOWN_EXTRA)
const allowedPunctuation = new Set(".,?!;:'\"()[]{}-–—…’‘“”/\\&%$#@*+=<>_~^|`")
const clauseBreaks = new Set(".!?,;:—–(…[{\"“")
const sentenceEnds = new Set('.!?…')
const tokenRegex = /\[\[[A-Za-z][A-Za-z0-9_.:-]*\]\]|~[a-z]+|[A-Za-z]+|\d+(?:[.,]\d+)*|\s+|./gs
const grammarTagRegex = /^\[\[([a-z][a-z0-9_.:-]*)\]\]$/i
const wordRegex = /^[A-Za-z]/
const alphaRegex = /^[A-Za-z]+$/
const wordLettersRegex = /[A-Za-z]+/g
const asciiAlnumRegex = /^[A-Za-z0-9]$/
const forwardShift = dictFrom(data._FWD_MAP)
const inverseShift = dictFrom(data._INV_MAP)
const oldForwardShift = dictFrom(data.OLD_SHIFT)
const oldInverseShift = dictFrom(data.OLD_UNSHIFT)
const rootMeanings = dictFrom(data.ROOTS)
const compoundParts = new Map<string, readonly string[]>(Object.entries(data.COMPOUNDS))
const numberForms = dictFrom(data.NUMBERS)
const irregularForms = new Map<string, readonly [string, string]>(Object.entries(data.IRREGULAR))
const fusionIdioms = new Map<string, readonly string[]>(Object.entries(data.FUSION_IDIOMS))
const pronounClitics = dictFrom(data.PRONOUN_CLITICS)
const oldSuffixForms = new Map<string, readonly [string, string]>(Object.entries(data.OLD_SUFFIXES))
const oldPrefixForms = dictFrom(data.OLD_PREFIXES)
const modernMarkers = dictFrom(data.MODERN_GRAMMAR_MARKERS)
const oldMarkers = dictFrom(data.OLD_GRAMMAR_MARKERS)
const oldAndForms = new Set<string>([data.OLD_AND_INITIAL, data.OLD_AND_FINAL, data.OLD_AND_MEDIAL])
const oldParticles = new Set<string>([data.OLD_QUESTION_PARTICLE, data.OLD_CALL_PARTICLE])

function dictFrom<T>(value: Readonly<Record<string, T>>): Map<string, T> {
  return new Map(Object.entries(value))
}

function coreLengthFromTotal(total: number): number | undefined {
  if (total >= 4 && total <= 6) return total - 3
  if (total >= 8) return total - 4
  return undefined
}

function buildCompound(parts: readonly string[]): string {
  let output = ''
  for (const part of parts) {
    if (output && !VOWELS.has(output.at(-1)!) && !VOWELS.has(part[0])) output += 'a'
    output += part
  }
  if (STOPS.includes(output.at(-1)!)) output += 'un'
  return output
}

function consY(stem: string): boolean {
  return stem.length >= 2 && stem.endsWith('y') && !'aeiou'.includes(stem.at(-2)!)
}

function doubleOk(stem: string): boolean {
  if (doublingStems.has(stem)) return true
  if (stem.length < 3) return false
  const [a, b, c] = stem.slice(-3)
  if ('aeiouwxy'.includes(c) || !'aeiou'.includes(b) || 'aeiou'.includes(a)) return false
  return (stem.match(/[aeiouy]+/g) ?? []).length === 1
}

export function joinEnglish(stem: string, key: string): string {
  if (key === 'pl') {
    if (/(s|x|z|ch|sh)$/.test(stem)) return `${stem}es`
    if (consY(stem)) return `${stem.slice(0, -1)}ies`
    return `${stem}s`
  }
  if (key === 'past' || key === 'perf') {
    if (stem.endsWith('e')) return `${stem}d`
    if (consY(stem)) return `${stem.slice(0, -1)}ied`
    if (doubleOk(stem)) return `${stem}${stem.at(-1)}ed`
    return `${stem}ed`
  }
  if (key === 'prog') {
    if (stem.endsWith('ie')) return `${stem.slice(0, -2)}ying`
    if (stem.endsWith('e') && !/(ee|ye|oe)$/.test(stem)) return `${stem.slice(0, -1)}ing`
    if (doubleOk(stem)) return `${stem}${stem.at(-1)}ing`
    return `${stem}ing`
  }
  if (key === 'agt') {
    if (stem.endsWith('e')) return `${stem}r`
    if (consY(stem)) return `${stem.slice(0, -1)}ier`
    if (doubleOk(stem)) return `${stem}${stem.at(-1)}er`
    return `${stem}er`
  }
  if (key === 'sup') {
    if (stem.endsWith('e')) return `${stem}st`
    if (consY(stem)) return `${stem.slice(0, -1)}iest`
    if (doubleOk(stem)) return `${stem}${stem.at(-1)}est`
    return `${stem}est`
  }
  if (key === 'adv') {
    if (consY(stem)) return `${stem.slice(0, -1)}ily`
    if (/[^aeiou]le$/.test(stem)) return `${stem.slice(0, -1)}y`
    return `${stem}ly`
  }
  if (key === 'state') return consY(stem) ? `${stem.slice(0, -1)}iness` : `${stem}ness`
  if (key === 'full') return consY(stem) ? `${stem.slice(0, -1)}iful` : `${stem}ful`
  if (key === 'less') return `${stem}less`
  if (key === 'able') return `${stem.endsWith('e') ? stem.slice(0, -1) : stem}able`
  if (key === 'ment') return `${stem}ment`
  throw new Error(`Unknown suffix key: ${key}`)
}

function stemCandidates(word: string): string[] {
  const output: string[] = []
  for (let cut = 6; cut >= 1; cut--) {
    if (word.length - cut < 2) continue
    const base = word.slice(0, -cut)
    const options = /[cvzu]$|(?:rg|ng|dg)$/.test(base)
      ? [`${base}e`, base]
      : [base, `${base}e`]
    options.push(`${base}y`)
    if (base.length >= 2 && base.at(-1) === base.at(-2) && !'aeiou'.includes(base.at(-1)!)) {
      options.push(base.slice(0, -1))
    }
    for (const option of options) if (!output.includes(option)) output.push(option)
  }
  return output
}

function caseKind(word: string, solis = false): 'lower' | 'title' | 'upper' | 'mixed' {
  if (word.toLowerCase() === word) return 'lower'
  if (word.length === 1) return 'title'
  if (word.toUpperCase() === word) return 'upper'
  if (solis) {
    if (word.at(-1) === word.at(-1)?.toUpperCase() && word.slice(0, -1).toLowerCase() === word.slice(0, -1)) return 'title'
  } else if (word[0] === word[0].toUpperCase() && word.slice(1).toLowerCase() === word.slice(1)) {
    return 'title'
  }
  return 'mixed'
}

function solisCase(word: string, kind: string): string {
  if (kind === 'title') return `${word.slice(0, -1)}${word.at(-1)!.toUpperCase()}`
  if (kind === 'upper') return word.toUpperCase()
  return word
}

function englishCase(word: string, kind: string): string {
  if (kind === 'title') return `${word[0]?.toUpperCase() ?? ''}${word.slice(1)}`
  if (kind === 'upper') return word.toUpperCase()
  return word
}

function phraseKind(words: string[]): string {
  if (words.every((word) => word.toLowerCase() === word)) return 'lower'
  if (words.every((word) => word.toUpperCase() === word)) return 'upper'
  if (caseKind(words[0]) === 'title' && words.slice(1).every((word) => word.toLowerCase() === word)) return 'title'
  return 'mixed'
}

function isWhitespace(token: string): boolean {
  return /^\s+$/.test(token)
}

function isGrammarTag(token: string): boolean {
  return grammarTagRegex.test(token)
}

function tokenise(text: string): string[] {
  return text.match(tokenRegex) ?? []
}

function isWord(token: string): boolean {
  return wordRegex.test(token)
}

function validate(text: string): void {
  const invalid: Array<[number, string]> = []
  for (let index = 0; index < text.length; index++) {
    const char = text[index]
    if (/\s/u.test(char) || allowedPunctuation.has(char)) continue
    if (asciiAlnumRegex.test(char)) continue
    invalid.push([index, char])
  }
  if (invalid.length) {
    const shown = invalid.slice(0, 8).map(([index, char]) => `'${char}' at ${index}`).join(', ')
    const more = invalid.length > 8 ? ` (+${invalid.length - 8} more)` : ''
    throw new Error(`Invalid character(s): ${shown}${more}`)
  }
}

function isTagOrMarker(token: string): boolean {
  return isGrammarTag(token) || (token.startsWith('~') && /^[A-Za-z]+$/.test(token.slice(1)))
}

function andPosition(tokens: string[], index: number): 'initial' | 'final' | 'medial' {
  let before = index - 1
  while (true) {
    if (before < 0) return 'initial'
    const token = tokens[before]
    if (isTagOrMarker(token)) {
      before--
      continue
    }
    if (isWhitespace(token)) {
      if (token.includes('\n')) return 'initial'
      before--
      continue
    }
    if (clauseBreaks.has(token)) return 'initial'
    break
  }
  let after = index + 1
  while (true) {
    if (after >= tokens.length) return 'final'
    const token = tokens[after]
    if (isTagOrMarker(token)) {
      after++
      continue
    }
    if (isWhitespace(token)) {
      if (token.includes('\n')) return 'final'
      after++
      continue
    }
    if (sentenceEnds.has(token)) return 'final'
    return 'medial'
  }
}

function particlePlan(tokens: string[]): Map<number, string> {
  const plan = new Map<number, string>()
  let start: number | undefined
  let pending = true
  const stack: Array<{ quote: string; start: number | undefined; pending: boolean }> = []
  for (let index = 0; index < tokens.length; index++) {
    const token = tokens[index]
    if (isWhitespace(token)) {
      if (token.includes('\n')) {
        start = undefined
        pending = true
      }
      continue
    }
    if (pending && isTagOrMarker(token)) {
      if (start === undefined) start = index
      continue
    }
    const char = token[0]
    if (asciiAlnumRegex.test(char)) {
      if (pending) {
        start = index
        pending = false
      }
      continue
    }
    if (sentenceEnds.has(token)) {
      if (start !== undefined) {
        if (token === '?') plan.set(start, data.Q_PARTICLE)
        else if (token === '!') plan.set(start, data.CALL_PARTICLE)
      }
      start = undefined
      pending = true
      continue
    }
    if (token === '”' || (token === '"' && stack.length && stack.at(-1)?.quote === '"')) {
      const previous = stack.pop()
      if (previous) {
        start = previous.start
        pending = previous.pending
      }
      continue
    }
    if (token === '“' || token === '"') {
      stack.push({ quote: token, start, pending })
      start = undefined
      pending = true
    }
  }
  return plan
}

function head(word: string): string {
  if (word.length >= 6) return word.slice(0, -2)
  if (word.length >= 4) return word.slice(0, -1)
  return word
}

function lastVowelIsBack(word: string): boolean {
  for (let index = word.length - 1; index >= 0; index--) {
    const char = word[index]
    if (VOWELS.has(char)) return BACK_VOWELS.has(char)
  }
  return true
}

function syllables(word: string): Array<[number, number]> {
  const units: Array<{ start: number; vowel: boolean }> = []
  let position = 0
  while (position < word.length) {
    const pair = word.slice(position, position + 2)
    const unit = DIGRAPHS.has(pair) ? pair : word[position]
    const glide = unit === 'y' && position + 1 < word.length && VOWELS.has(word[position + 1])
    units.push({ start: position, vowel: VOWELS.has(unit[0]) && !glide })
    position += unit.length
  }
  const nuclei = units.flatMap((unit, index) => unit.vowel ? [index] : [])
  if (!nuclei.length) return [[0, word.length]]
  const cuts = [0]
  for (let i = 0; i < nuclei.length - 1; i++) {
    const a = nuclei[i]
    const b = nuclei[i + 1]
    const middle = b - a - 1
    cuts.push(units[a + 1 + Math.floor(middle / 2)].start)
  }
  cuts.push(word.length)
  return cuts.slice(0, -1).map((cut, index) => [cut, cuts[index + 1]])
}

function firstVowel(word: string, start = 0): number {
  for (let index = start; index < word.length; index++) if (VOWELS.has(word[index])) return index
  return start
}

function bindingSuffix(word: string): string {
  const hash = [...word].reduce((sum, char, index) => sum + (index + 1) * (char.charCodeAt(0) - 96), 0)
  const vowel = 'oauei'[hash % 5]
  const consonant = 'rlnmvsd'[Math.floor(hash / 5) % 7]
  const end = STOPS[Math.floor(hash / 35) % 4]
  const vowel2 = 'aouie'[Math.floor(hash / 140) % 5]
  const consonant2 = 'rnlsmdv'[Math.floor(hash / 700) % 7]
  const coreEndsVowel = VOWELS.has(forwardShift.get(word.at(-1)!)!)
  if (word.length <= 3) return coreEndsVowel ? `${consonant}${vowel}${end}` : `${vowel}${consonant}${end}`
  return coreEndsVowel ? `${consonant}${vowel}${consonant2}${end}` : `${vowel}${consonant}${vowel2}${end}`
}

function shift(word: string): string {
  return [...word].map((char) => forwardShift.get(char)!).join('')
}

function unshift(word: string): string {
  return [...word].map((char) => inverseShift.get(char)!).join('')
}

function oldShift(word: string): string {
  return [...word].map((char) => oldForwardShift.get(char)!).join('')
}

function oldUnshift(word: string): string {
  return [...word].map((char) => oldInverseShift.get(char)!).join('')
}

function oldBindingSuffix(word: string): string {
  const hash = [...word].reduce((sum, char, index) => sum + (index + 1) * (char.charCodeAt(0) - 96), 0)
  const consonants = 'rlnmvsd'
  return word.length <= 3 ? `a${consonants[hash % 7]}m` : `a${consonants[hash % 7]}um`
}

function oldLoan(word: string): string {
  return `ur${oldShift(word)}${oldBindingSuffix(word)}`
}

function oldCaseKind(word: string): 'lower' | 'title' | 'upper' | 'mixed' {
  if (word.toLowerCase() === word) return 'lower'
  if (word.length === 1) return 'title'
  if (word.toUpperCase() === word) return 'upper'
  if (word[0] === word[0].toUpperCase() && word.slice(1).toLowerCase() === word.slice(1)) return 'title'
  return 'mixed'
}

type EngineDirection = 'en2sol' | 'sol2en' | 'en2old' | 'old2en'
type Engine = {
  toSolis(text: string): string
  toEnglish(text: string): string
  explain(text: string, direction?: EngineDirection): TranslationResult
  say(text: string): string
  pronounce(word: string): string
}

class ModernSolis implements Engine {
  private readonly fwd: Map<string, string> = dictFrom(data.LEXICON)
  private readonly rev = new Map<string, string>()
  private readonly rootsOf = new Map<string, readonly string[]>()
  private readonly tailList: Array<[string, string]> = []
  private readonly prefixList: Array<[string, string]> = []
  private readonly prefixSolis = new Map<string, string>()
  private readonly irregularOf = irregularForms
  private readonly grammarToMarker = modernMarkers
  private readonly markerToGrammar = new Map<string, string>()
  private readonly phrases = new Set<string>()
  private readonly maxPhraseWords: number
  private readonly stems = new Set<string>()
  private readonly cache = new Map<string, [string, string]>()

  constructor() {
    for (const [english, parts] of compoundParts) {
      this.fwd.set(english, buildCompound(parts))
      this.rootsOf.set(english, parts)
    }
    for (const [english, solis] of numberForms) this.fwd.set(english, solis)
    for (const [key, , back, front] of suffixes) {
      this.tailList.push([back, key], [front, key])
    }
    this.tailList.sort((a, b) => b[0].length - a[0].length || a[0].localeCompare(b[0]))
    for (const [english, , solis] of prefixes) {
      this.prefixList.push([solis, english])
      this.prefixSolis.set(english, solis)
    }
    this.prefixList.sort((a, b) => b[0].length - a[0].length)
    for (const [form, [stem, key]] of irregularForms) {
      this.fwd.set(form, this.attach(this.core(stem), key))
    }
    for (const phrase of data.FUSIONS) {
      const words = phrase.split(' ')
      const idiom = fusionIdioms.get(phrase)
      const value = idiom
        ? buildCompound(idiom)
        : `${words.slice(0, -1).map((word) => head(this.fwd.get(word)!)).join('')}${this.fwd.get(words.at(-1)!)!}`
      this.fwd.set(phrase, value)
    }
    for (const [phrase, roots] of fusionIdioms) {
      if (!this.fwd.has(phrase)) this.fwd.set(phrase, buildCompound(roots))
    }
    for (const [pronoun, clitics] of data.PRONOUN_CONTRACTIONS) {
      for (const clitic of clitics) {
        this.fwd.set(`${pronoun}'${clitic}`, `${head(this.fwd.get(pronoun)!)}${pronounClitics.get(clitic)!}`)
      }
    }
    for (const [english, verb] of Object.entries(data.NEG_CONTRACTIONS)) {
      this.fwd.set(english, `${head(this.fwd.get(verb)!)}nu`)
    }
    this.fwd.set("let's", `${head(this.fwd.get('let')!)}sa`)
    for (const [english, solis] of this.fwd) {
      this.rev.set(solis, english)
    }
    for (const form of [data.AND_INITIAL, data.AND_FINAL, data.AND_MEDIAL]) this.rev.set(form, 'and')
    for (const [tag, marker] of this.grammarToMarker) this.markerToGrammar.set(marker, tag)
    this.phrases = new Set([...this.fwd.keys()].filter((word) => word.includes(' ') || word.includes("'")))
    this.maxPhraseWords = Math.max(...[...this.phrases].map((word) => (word.match(/[a-z]+/g) ?? []).length))
    for (const word of this.fwd.keys()) {
      if (alphaRegex.test(word) && !functionWords.has(word) && !Object.hasOwn(data.NUMBERS, word) && !this.irregularOf.has(word)) {
        this.stems.add(word)
      }
    }
    for (const word of knownExtra) this.stems.add(word)
    for (const word of functionWords) this.stems.delete(word)
  }

  private core(stem: string): string {
    return this.fwd.get(stem) ?? `${shift(stem)}${bindingSuffix(stem)}`
  }

  private attach(solis: string, key: string): string {
    const row = suffixes.find((suffix) => suffix[0] === key)!
    return solis + (lastVowelIsBack(solis) ? row[2] : row[3])
  }

  private build(node: AnalysisNode): string {
    if (node.kind === 'leaf') return this.core(node.stem)
    if (node.kind === 'suf') return this.attach(this.build(node.child), node.key)
    return `${this.prefixSolis.get(node.key)!}${this.build(node.child)}`
  }

  private describeNode(node: AnalysisNode): string {
    if (node.kind === 'leaf') return `${node.stem} (${this.fwd.has(node.stem) ? 'lexicon' : 'shifted'})`
    if (node.kind === 'suf') return `${this.describeNode(node.child)} +${node.key.toUpperCase()}`
    return `${node.key.toUpperCase()}- ${this.describeNode(node.child)}`
  }

  private heuristicOk(stem: string, key: string): boolean {
    if (doNotSplit.has(stem) || functionWords.has(stem)) return false
    if (!/[aeiouy]/.test(stem)) return false
    return stem.length >= (key === 'pl' ? 3 : 4)
  }

  private stemNode(stem: string, depth: number, heurOk: boolean): AnalysisNode | undefined {
    if (this.stems.has(stem)) return { kind: 'leaf', stem }
    const sub = this.analyse(stem, depth + 1, false)
    if (sub) return sub
    if (heurOk) return { kind: 'leaf', stem }
    return undefined
  }

  private analyse(word: string, depth = 0, heur = true): AnalysisNode | undefined {
    if (depth > 3 || doNotSplit.has(word) || word.length < 4) return undefined
    const candidates = stemCandidates(word)
    for (const key of suffixOrder) {
      if (key === 'pl' && /(ss|us|is|ous)$/.test(word)) continue
      const heurOk = heur && heuristicKeys.has(key)
      for (const stem of candidates) {
        if (stem.length < 2 || joinEnglish(stem, key) !== word) continue
        if (functionWords.has(stem) || (doNotSplit.has(stem) && !heurOk)) continue
        const node = this.stemNode(stem, depth, heurOk && this.heuristicOk(stem, key))
        if (node) return { kind: 'suf', key, child: node }
      }
    }
    for (const [english] of prefixes) {
      if (word.startsWith(english) && word.length >= english.length + 3) {
        const stem = word.slice(english.length)
        if (functionWords.has(stem)) continue
        const node = this.stemNode(stem, depth, false)
        if (node) return { kind: 'pre', key: english, child: node }
      }
    }
    return undefined
  }

  private parse(word: string, depth = 0): ParsedWord | undefined {
    const lexical = this.rev.get(word)
    if (lexical) return { english: lexical, tree: { kind: 'lex', word } }
    const coreLength = coreLengthFromTotal(word.length)
    if (coreLength !== undefined && STOPS.includes(word.at(-1)!)) {
      const english = unshift(word.slice(0, coreLength))
      if (bindingSuffix(english) === word.slice(coreLength)) {
        return { english, tree: { kind: 'plain', word, coreLength } }
      }
    }
    if (depth >= 3) return undefined
    for (const [tail, key] of this.tailList) {
      if (word.length > tail.length && word.endsWith(tail)) {
        const result = this.parse(word.slice(0, -tail.length), depth + 1)
        if (result) return { english: joinEnglish(result.english, key), tree: { kind: 'suf', key, tail, child: result.tree } }
      }
    }
    for (const [prefix, englishPrefix] of this.prefixList) {
      if (word.length > prefix.length && word.startsWith(prefix)) {
        const result = this.parse(word.slice(prefix.length), depth + 1)
        if (result) return { english: `${englishPrefix}${result.english}`, tree: { kind: 'pre', key: englishPrefix, prefix, child: result.tree } }
      }
    }
    return undefined
  }

  private describeTree(tree: ParseTree): string {
    if (tree.kind === 'lex') return 'lexicon'
    if (tree.kind === 'plain') return 'shifted'
    if (tree.kind === 'suf') return `${this.describeTree(tree.child)} +${tree.key.toUpperCase()}`
    return `${tree.key.toUpperCase()}- ${this.describeTree(tree.child)}`
  }

  private stressIndex(tree: ParseTree): number {
    if (tree.kind === 'lex') return firstVowel(tree.word)
    if (tree.kind === 'plain') return firstVowel(tree.word, tree.coreLength)
    if (tree.kind === 'suf') return this.stressIndex(tree.child)
    return tree.prefix.length + this.stressIndex(tree.child)
  }

  private encodeLower(lower: string): [string, string] {
    const cached = this.cache.get(lower)
    if (cached) return cached
    const exact = this.fwd.get(lower)
    if (exact) {
      const result: [string, string] = [exact, 'lexicon']
      this.cache.set(lower, result)
      return result
    }
    const node = this.analyse(lower)
    if (node) {
      const candidate = this.build(node)
      const back = this.parse(candidate)
      if (back?.english === lower) {
        const result: [string, string] = [candidate, this.describeNode(node)]
        this.cache.set(lower, result)
        return result
      }
    }
    const result: [string, string] = [`${shift(lower)}${bindingSuffix(lower)}`, 'shifted']
    this.cache.set(lower, result)
    return result
  }

  private encodeWord(word: string, tokens?: string[], index?: number): [string, string] {
    const kind = caseKind(word)
    const lower = word.toLowerCase()
    if (kind !== 'mixed') {
      if (lower === 'and' && tokens && index !== undefined) {
        const position = andPosition(tokens, index)
        const form = position === 'initial' ? data.AND_INITIAL : position === 'final' ? data.AND_FINAL : data.AND_MEDIAL
        return [solisCase(form, kind), 'clause-linker']
      }
      const [solis, explanation] = this.encodeLower(lower)
      return [solisCase(solis, kind), explanation]
    }
    const shifted = [...shift(lower)].map((char, i) => word[i] === word[i].toUpperCase() ? char.toUpperCase() : char).join('')
    return [`${shifted}${bindingSuffix(lower)}`, 'shifted']
  }

  private decodeWord(word: string): [string, string] {
    const kind = caseKind(word, true)
    const lower = word.toLowerCase()
    if (kind !== 'mixed') {
      const result = this.parse(lower)
      if (result) return [englishCase(result.english, kind), this.describeTree(result.tree)]
      return [englishCase(unshift(lower), kind), 'shifted (non-canonical)']
    }
    let coreLength = coreLengthFromTotal(lower.length)
    let canonical = false
    if (coreLength !== undefined && STOPS.includes(lower.at(-1)!)) {
      const english = unshift(lower.slice(0, coreLength))
      canonical = bindingSuffix(english) === lower.slice(coreLength)
    }
    if (!canonical) coreLength = lower.length
    let english = unshift(lower.slice(0, coreLength))
    english = [...english].map((char, i) => word[i] === word[i].toUpperCase() ? char.toUpperCase() : char).join('')
    return [english, canonical ? 'shifted' : 'shifted (non-canonical)']
  }

  private matchPhrase(tokens: string[], index: number): { end: number; key: string; kind: string } | undefined {
    const ends: number[] = []
    let tokenIndex = index
    let words = 1
    while (words < this.maxPhraseWords && tokenIndex + 2 < tokens.length) {
      const separator = tokens[tokenIndex + 1]
      const next = tokens[tokenIndex + 2]
      if (![' ', "'"].includes(separator) || !isWord(next)) break
      tokenIndex += 2
      words++
      ends.push(tokenIndex + 1)
    }
    for (const end of ends.reverse()) {
      const key = tokens.slice(index, end).join('').toLowerCase()
      if (!this.phrases.has(key)) continue
      const kind = phraseKind(tokens.slice(index, end).filter((_, i) => i % 2 === 0))
      if (kind !== 'mixed') return { end, key, kind }
    }
    return undefined
  }

  private translate(text: string, direction: 'en2sol' | 'sol2en', trace?: TraceEntry[]): string {
    validate(text)
    const tokens = tokenise(text)
    const output: string[] = []
    if (direction === 'en2sol') {
      const plan = particlePlan(tokens)
      for (let index = 0; index < tokens.length; index++) {
        const particle = plan.get(index)
        if (particle) {
          output.push(`${particle} `)
          trace?.push(['(sentence)', particle, particle === data.Q_PARTICLE ? 'question particle' : 'call particle'])
        }
        const token = tokens[index]
        const tagMatch = grammarTagRegex.exec(token)
        if (tagMatch) {
          const tag = tagMatch[1].toLowerCase()
          const marker = this.grammarToMarker.get(tag)
          if (!marker) throw new Error(`Unknown Solis grammar operator [[${tag}]]`)
          output.push(marker)
          trace?.push([token, marker, `grammatical operator: ${tag}`])
        } else if (token.startsWith('~') && this.markerToGrammar.has(token)) {
          output.push(token)
        } else if (isWord(token)) {
          const match = this.matchPhrase(tokens, index)
          if (match) {
            const result = solisCase(this.fwd.get(match.key)!, match.kind)
            output.push(result)
            trace?.push([tokens.slice(index, match.end).join(''), result, 'fused group'])
            index = match.end - 1
            continue
          }
          const [result, explanation] = this.encodeWord(token, tokens, index)
          output.push(result)
          trace?.push([token, result, explanation])
        } else output.push(token)
      }
      return output.join('')
    }
    for (let index = 0; index < tokens.length; index++) {
      const token = tokens[index]
      const tag = this.markerToGrammar.get(token)
      if (tag) {
        const restored = `[[${tag}]]`
        output.push(restored)
        trace?.push([token, restored, `grammatical operator: ${tag}`])
      } else if (isWord(token)) {
        if (token === data.Q_PARTICLE || token === data.CALL_PARTICLE) {
          trace?.push([token, '(dropped)', 'particle'])
          if (index + 1 < tokens.length && isWhitespace(tokens[index + 1])) {
            const rest = tokens[index + 1].slice(1)
            if (rest) output.push(rest)
            index++
          }
          continue
        }
        const [result, explanation] = this.decodeWord(token)
        output.push(result)
        trace?.push([token, result, explanation])
      } else output.push(token)
    }
    return output.join('')
  }

  toSolis(text: string): string {
    return this.translate(text, 'en2sol')
  }

  toEnglish(text: string): string {
    return this.translate(text, 'sol2en')
  }

  explain(text: string, direction: EngineDirection = 'en2sol'): TranslationResult {
    const trace: TraceEntry[] = []
    const result = this.translate(text, direction === 'sol2en' ? 'sol2en' : 'en2sol', trace)
    return { result, trace }
  }

  pronounce(word: string): string {
    const lower = word.toLowerCase()
    if (lower === data.Q_PARTICLE || lower === data.CALL_PARTICLE) return lower
    const parsed = this.parse(lower)
    const stress = parsed ? this.stressIndex(parsed.tree) : firstVowel(lower)
    const spans = syllables(lower)
    if (spans.length === 1) return lower
    return spans.map(([start, end]) => {
      const part = lower.slice(start, end)
      return start <= stress && stress < end ? part.toUpperCase() : part
    }).join('-')
  }

  say(text: string): string {
    validate(text)
    return tokenise(text).map((token) => isWord(token) ? this.pronounce(token) : token).join('')
  }

  stats(text: string): WordStats {
    const words = text.match(wordLettersRegex) ?? []
    if (!words.length) return { words: 0, avg: 0, max: 0 }
    const lengths = words.map((word) => word.length)
    return { words: words.length, avg: lengths.reduce((sum, length) => sum + length, 0) / words.length, max: Math.max(...lengths) }
  }

  lexiconRows(): LexiconRow[] {
    return [...this.fwd.keys()].sort().map((english) => {
      let note = ''
      const roots = this.rootsOf.get(english)
      if (roots) {
        note = roots.map((root) => `${root} '${rootMeanings.get(root)!.split(',')[0]}'`).join(' + ')
      } else if (this.irregularOf.has(english)) {
        const [stem, key] = this.irregularOf.get(english)!
        note = `${stem} +${key.toUpperCase()}`
      } else if (this.phrases.has(english)) note = 'fused'
      else if (Object.hasOwn(data.NUMBERS, english)) note = 'number'
      return { english, solis: this.fwd.get(english)!, note }
    })
  }
}

class OldSolis implements Engine {
  private readonly grammarToMarker = oldMarkers
  private readonly markerToGrammar = new Map<string, string>()
  private readonly fwd: Map<string, string> = dictFrom(data.OLD_LEXICON)
  private readonly rev = new Map<string, string>()
  private readonly phrases = new Set<string>()
  private readonly maxPhraseWords: number
  private readonly stems = new Set<string>()
  private readonly tailList: Array<[string, string]> = []
  private readonly prefixList: Array<[string, string]> = []
  private readonly cache = new Map<string, [string, string]>()

  constructor() {
    for (const [english, parts] of compoundParts) {
      if (!this.fwd.has(english)) this.fwd.set(english, buildCompound(parts))
    }
    for (const [english, form] of numberForms) if (!this.fwd.has(english)) this.fwd.set(english, form)
    for (const phrase of data.FUSIONS) {
      const words = phrase.split(' ')
      const idiom = fusionIdioms.get(phrase)
      if (idiom) {
        this.fwd.set(phrase, buildCompound(idiom))
      } else if (words.every((word) => this.fwd.has(word))) {
        this.fwd.set(phrase, `${words.slice(0, -1).map((word) => head(this.fwd.get(word)!)).join('')}${this.fwd.get(words.at(-1)!)!}`)
      }
    }
    this.fwd.set('is a', 'esuna')
    this.fwd.set('of a', 'othuna')
    this.fwd.set('into the', 'keldana')
    this.fwd.set('they are', 'thalara')
    for (const [english, form] of this.fwd) {
      if (this.rev.has(form) && this.rev.get(form) !== english) {
        this.fwd.delete(english)
        continue
      }
      this.rev.set(form, english)
    }
    this.phrases = new Set([...this.fwd.keys()].filter((word) => word.includes(' ') || word.includes("'")))
    this.maxPhraseWords = Math.max(1, ...[...this.phrases].map((word) => (word.match(/[a-z]+/g) ?? []).length))
    for (const word of this.fwd.keys()) if (alphaRegex.test(word)) this.stems.add(word)
    for (const word of knownExtra) this.stems.add(word)
    for (const word of Object.keys(data.LEXICON)) if (alphaRegex.test(word)) this.stems.add(word)
    for (const [key, pair] of oldSuffixForms) {
      this.tailList.push([pair[0], key], [pair[1], key])
    }
    this.tailList.sort((a, b) => b[0].length - a[0].length || a[0].localeCompare(b[0]))
    for (const [english, solis] of oldPrefixForms) this.prefixList.push([solis, english])
    this.prefixList.sort((a, b) => b[0].length - a[0].length)
    for (const [tag, marker] of this.grammarToMarker) this.markerToGrammar.set(marker, tag)
  }

  private core(stem: string): string {
    return this.fwd.get(stem) ?? oldLoan(stem)
  }

  private attach(form: string, key: string): string {
    const pair = oldSuffixForms.get(key)!
    return form + (lastVowelIsBack(form) ? pair[0] : pair[1])
  }

  private fallbackParse(form: string): string | undefined {
    if (!form.startsWith('ur')) return undefined
    const body = form.slice(2)
    for (const suffixLength of [3, 4]) {
      if (body.length <= suffixLength) continue
      const core = body.slice(0, -suffixLength)
      const suffix = body.slice(-suffixLength)
      const english = oldUnshift(core)
      if (
        oldBindingSuffix(english) === suffix &&
        ((english.length <= 3 && suffixLength === 3) || (english.length > 3 && suffixLength === 4))
      ) return english
    }
    return undefined
  }

  private parse(form: string, depth = 0): string | undefined {
    const lexical = this.rev.get(form)
    if (lexical) return lexical
    const fallback = this.fallbackParse(form)
    if (fallback !== undefined) return fallback
    if (depth >= 3) return undefined
    for (const [tail, key] of this.tailList) {
      if (form.length > tail.length && form.endsWith(tail)) {
        const base = this.parse(form.slice(0, -tail.length), depth + 1)
        if (base) return joinEnglish(base, key)
      }
    }
    for (const [prefix, english] of this.prefixList) {
      if (form.startsWith(prefix) && form.length > prefix.length) {
        const base = this.parse(form.slice(prefix.length), depth + 1)
        if (base) return english + base
      }
    }
    return undefined
  }

  private encodeLower(lower: string, depth = 0): [string, string] {
    const cached = this.cache.get(lower)
    if (cached) return cached
    const known = this.fwd.get(lower)
    if (known) {
      const result: [string, string] = [known, 'Old Solis inherited lexeme/root compound']
      this.cache.set(lower, result)
      return result
    }
    let result: [string, string] | undefined
    const irregular = irregularForms.get(lower)
    if (irregular) {
      const [stem, key] = irregular
      const candidate = this.attach(this.core(stem), key)
      if (this.parse(candidate) === lower) result = [candidate, `Old Solis ${key} allomorph`]
    }
    if (!result && depth < 2) {
      for (const key of suffixOrder) {
        for (const stem of stemCandidates(lower)) {
          if (stem.length < 2 || joinEnglish(stem, key) !== lower) continue
          if (!this.stems.has(stem) && !this.fwd.has(stem)) continue
          const candidate = this.attach(this.encodeLower(stem, depth + 1)[0], key)
          if (this.parse(candidate) === lower) {
            result = [candidate, `Old Solis stem + ${key.toUpperCase()}`]
            break
          }
        }
        if (result) break
      }
    }
    if (!result && depth < 2) {
      const oldPrefixes = [...oldPrefixForms].sort((a, b) => b[0].length - a[0].length)
      for (const [prefix, oldPrefix] of oldPrefixes) {
        if (!lower.startsWith(prefix) || lower.length < prefix.length + 3) continue
        const stem = lower.slice(prefix.length)
        if (!this.stems.has(stem) && !this.fwd.has(stem)) continue
        const candidate = oldPrefix + this.encodeLower(stem, depth + 1)[0]
        if (this.parse(candidate) === lower) {
          result = [candidate, `Old Solis ${prefix.toUpperCase()} prefix`]
          break
        }
      }
    }
    result ??= [oldLoan(lower), 'Old Solis marked loan']
    this.cache.set(lower, result)
    return result
  }

  private matchPhrase(tokens: string[], index: number): { end: number; key: string; kind: string } | undefined {
    const ends: number[] = []
    let tokenIndex = index
    let words = 1
    while (words < this.maxPhraseWords && tokenIndex + 2 < tokens.length) {
      const separator = tokens[tokenIndex + 1]
      const next = tokens[tokenIndex + 2]
      if (![' ', "'"].includes(separator) || !isWord(next)) break
      tokenIndex += 2
      words++
      ends.push(tokenIndex + 1)
    }
    for (const end of ends.reverse()) {
      const key = tokens.slice(index, end).join('').toLowerCase()
      if (!this.phrases.has(key)) continue
      const kind = phraseKind(tokens.slice(index, end).filter((_, i) => i % 2 === 0))
      if (kind !== 'mixed') return { end, key, kind }
    }
    return undefined
  }

  private encodeWord(word: string, tokens?: string[], index?: number): [string, string] {
    const kind = oldCaseKind(word)
    const lower = word.toLowerCase()
    if (kind === 'mixed') {
      const raw = oldLoan(lower)
      const chars = [...raw]
      for (let i = 0; i < word.length; i++) if (word[i] === word[i].toUpperCase()) chars[2 + i] = chars[2 + i].toUpperCase()
      return [chars.join(''), 'Old Solis mixed-case loan']
    }
    if (lower === 'and' && tokens && index !== undefined) {
      const position = andPosition(tokens, index)
      const form = position === 'initial' ? data.OLD_AND_INITIAL : position === 'final' ? data.OLD_AND_FINAL : data.OLD_AND_MEDIAL
      return [kind === 'title' ? `${form[0].toUpperCase()}${form.slice(1)}` : kind === 'upper' ? form.toUpperCase() : form, 'Old Solis clause linker']
    }
    const [form, explanation] = this.encodeLower(lower)
    const cased = kind === 'title' ? `${form[0].toUpperCase()}${form.slice(1)}` : kind === 'upper' ? form.toUpperCase() : form
    return [cased, explanation]
  }

  private decodeWord(word: string): [string, string] {
    const kind = oldCaseKind(word)
    const lower = word.toLowerCase()
    if (kind === 'mixed') {
      let decoded = this.fallbackParse(lower)
      if (decoded === undefined) decoded = lower.startsWith('ur') ? oldUnshift(lower.slice(2)) : oldUnshift(lower)
      const offset = lower.startsWith('ur') ? 2 : 0
      const chars = [...decoded]
      for (let i = 0; i < Math.min(chars.length, word.length - offset); i++) {
        if (word[offset + i] === word[offset + i].toUpperCase()) chars[i] = chars[i].toUpperCase()
      }
      return [chars.join(''), 'Old Solis mixed-case decode']
    }
    const result = this.parse(lower)
    const english = result ?? oldUnshift(lower)
    const cased = kind === 'title' ? `${english[0]?.toUpperCase() ?? ''}${english.slice(1)}` : kind === 'upper' ? english.toUpperCase() : english
    return [cased, result === undefined ? 'Old Solis non-canonical inverse' : 'Old Solis lexical/morphological parse']
  }

  private translate(text: string, direction: 'en2old' | 'old2en', trace?: TraceEntry[]): string {
    validate(text)
    const tokens = tokenise(text)
    const output: string[] = []
    if (direction === 'en2old') {
      const plan = particlePlan(tokens)
      for (let index = 0; index < tokens.length; index++) {
        const planned = plan.get(index)
        if (planned) {
          const particle = planned === data.Q_PARTICLE ? data.OLD_QUESTION_PARTICLE : data.OLD_CALL_PARTICLE
          output.push(`${particle} `)
          trace?.push(['(sentence)', particle, 'Old Solis sentence particle'])
        }
        const token = tokens[index]
        const tagMatch = grammarTagRegex.exec(token)
        if (tagMatch) {
          const tag = tagMatch[1].toLowerCase()
          const marker = this.grammarToMarker.get(tag)
          if (!marker) throw new Error(`Unknown Old Solis grammar operator [[${tag}]]`)
          output.push(marker)
          trace?.push([token, marker, `Old Solis operator: ${tag}`])
        } else if (token.startsWith('~') && this.markerToGrammar.has(token)) output.push(token)
        else if (isWord(token)) {
          const match = this.matchPhrase(tokens, index)
          if (match) {
            const form = this.fwd.get(match.key)!
            const converted = match.kind === 'title' ? `${form[0].toUpperCase()}${form.slice(1)}` : match.kind === 'upper' ? form.toUpperCase() : form
            output.push(converted)
            trace?.push([tokens.slice(index, match.end).join(''), converted, 'Old Solis inherited fusion'])
            index = match.end - 1
            continue
          }
          const [converted, explanation] = this.encodeWord(token, tokens, index)
          output.push(converted)
          trace?.push([token, converted, explanation])
        } else output.push(token)
      }
      return output.join('')
    }
    for (let index = 0; index < tokens.length; index++) {
      const token = tokens[index]
      const tag = this.markerToGrammar.get(token)
      if (tag) {
        const restored = `[[${tag}]]`
        output.push(restored)
        trace?.push([token, restored, 'Old Solis operator'])
      } else if (isWord(token)) {
        const lower = token.toLowerCase()
        if (oldParticles.has(lower)) {
          trace?.push([token, '(dropped)', 'Old Solis sentence particle'])
          if (index + 1 < tokens.length && isWhitespace(tokens[index + 1])) {
            const rest = tokens[index + 1].slice(1)
            if (rest) output.push(rest)
            index++
          }
        } else if (oldAndForms.has(lower)) {
          const form = 'and'
          output.push(kindCasedOld(form, oldCaseKind(token)))
        } else {
          const [converted, explanation] = this.decodeWord(token)
          output.push(converted)
          trace?.push([token, converted, explanation])
        }
      } else output.push(token)
    }
    return output.join('')
  }

  toSolis(text: string): string {
    return this.translate(text, 'en2old')
  }

  toEnglish(text: string): string {
    return this.translate(text, 'old2en')
  }

  explain(text: string, direction: EngineDirection = 'en2old'): TranslationResult {
    const trace: TraceEntry[] = []
    const result = this.translate(text, direction === 'old2en' ? 'old2en' : 'en2old', trace)
    return { result, trace }
  }

  pronounce(word: string): string {
    const lower = word.toLowerCase()
    const spans = syllables(lower)
    if (spans.length <= 1) return lower
    const first = spans.find(([start, end]) => [...lower.slice(start, end)].some((char) => VOWELS.has(char)))?.[0] ?? 0
    return spans.map(([start, end]) => {
      const part = lower.slice(start, end)
      return start <= first && first < end ? part.toUpperCase() : part
    }).join('-')
  }

  say(text: string): string {
    validate(text)
    return tokenise(text).map((token) => isWord(token) ? this.pronounce(token) : token).join('')
  }
}

function kindCasedOld(word: string, kind: string): string {
  if (kind === 'title') return `${word[0].toUpperCase()}${word.slice(1)}`
  if (kind === 'upper') return word.toUpperCase()
  return word
}

const modern = new ModernSolis()
const old = new OldSolis()

export type Era = 'modern' | 'old'
export type Direction = 'english-to-solis' | 'solis-to-english'

export function translate(text: string, era: Era, direction: Direction): string {
  const engine = era === 'modern' ? modern : old
  return direction === 'english-to-solis' ? engine.toSolis(text) : engine.toEnglish(text)
}

export function explain(text: string, era: Era, direction: Direction): TranslationResult {
  const engine = era === 'modern' ? modern : old
  const mode = direction === 'english-to-solis' ? (era === 'modern' ? 'en2sol' : 'en2old') : (era === 'modern' ? 'sol2en' : 'old2en')
  return engine.explain(text, mode)
}

export function say(text: string, era: Era, translateFirst = false): string {
  const engine = era === 'modern' ? modern : old
  return engine.say(translateFirst ? engine.toSolis(text) : text)
}

export function getStats(text: string): WordStats {
  return modern.stats(text)
}

export function getLexicon(): LexiconRow[] {
  return modern.lexiconRows()
}

export const solisReferences = {
  roots: data.ROOTS,
  modernRules: `Sound shift: vowels rotate and consonants harden. Titles capitalize the final letter. A binding suffix marks shifted words; suffixes harmonize with the last vowel. Question and exclamation particles begin sentences. Old Solis uses inherited compounds, first-letter capitalization, and marked loans.`,
}
