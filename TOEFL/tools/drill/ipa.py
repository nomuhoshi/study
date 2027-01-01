"""美式国际音标：CMU 发音词典 -> IPA；词典缺的词用 MANUAL 手写。"""
import re
import cmudict
_C = cmudict.dict()
V = {'AA':'ɑ','AE':'æ','AH':'ə','AO':'ɔ','AW':'aʊ','AY':'aɪ','EH':'ɛ','ER':'ɝ','EY':'eɪ','IH':'ɪ','IY':'i','OW':'oʊ','OY':'ɔɪ','UH':'ʊ','UW':'u'}
K = {'B':'b','CH':'tʃ','D':'d','DH':'ð','F':'f','G':'ɡ','HH':'h','JH':'dʒ','K':'k','L':'l','M':'m','N':'n','NG':'ŋ','P':'p','R':'r','S':'s','SH':'ʃ','T':'t','TH':'θ','V':'v','W':'w','Y':'j','Z':'z','ZH':'ʒ'}
ONSETS = {'pl','pr','bl','br','tr','dr','kl','kr','ɡl','ɡr','fl','fr','θr','ʃr','sp','st','sk','sm','sn','sl','sw','tw','kw','ɡw','spl','spr','str','skr','skw','sf','hj','kj','pj','bj','fj','mj','nj','vj','tj','dj','sj','lj','θj','zj'}
MANUAL = {
 'furnaces':'ˈfɝnəsɪz','furnace':'ˈfɝnəs',
 'arose':'əˈroʊz','obsolete':'ˌɑbsəˈlit','inanimate':'ɪnˈænəmət','painstakingly':'ˈpeɪnzˌteɪkɪŋli','breakthrough':'ˈbreɪkˌθru','textile':'ˈtɛkˌstaɪl',
 'prairies':'ˈprɛriz','prairie':'ˈprɛri','whereas':'wɛrˈæz','overlap':'ˌoʊvɚˈlæp','overlaps':'ˌoʊvɚˈlæps','caterpillars':'ˈkætɚˌpɪlɚz','caterpillar':'ˈkætɚˌpɪlɚ',
 'interspecific':'ˌɪntɚspəˈsɪfɪk','planktonic':'plæŋkˈtɑnɪk','postulate':'ˈpɑstʃələt','acre':'ˈeɪkɚ','algae':'ˈældʒi','paramecium':'ˌpærəˈmisiəm',
 'globules':'ˈɡlɑbjulz','globule':'ˈɡlɑbjul','chondrules':'ˈkɑnˌdrulz','chondrule':'ˈkɑnˌdrul',
 'troller':'ˈtroʊlɚ','trollers':'ˈtroʊlɚz',
 'conveyances':'kənˈveɪənsəz','conveyance':'kənˈveɪəns','ridership':'ˈraɪdɚˌʃɪp','clientele':'ˌklaɪənˈtɛl',
 'hyperventilating':'ˌhaɪpɚˈvɛntəˌleɪtɪŋ','hallucinogens':'həˈlusənəˌdʒɛnz','primogeniture':'ˌpraɪmoʊˈdʒɛnɪtʃɚ','trances':'ˈtrænsəz','trance':'ˈtræns','redeposited':'ˌridɪˈpɑzɪtəd','aristocratic':'əˌrɪstəˈkrætɪk',
 'goldsmiths':'ˈɡoʊldˌsmɪθs','goldsmith':'ˈɡoʊldˌsmɪθ',
 'monarchy':'ˈmɑnɚki',
 'prerevolutionary':'ˌpriˌrɛvəˈluʃəˌnɛri',
 'neocolonialism':'ˌnioʊkəˈloʊniəˌlɪzəm','rhinoceroses':'raɪˈnɑsərəsɪz','one-sidedness':'ˌwənˈsaɪdɪdnəs',
 'outpouring':'ˈaʊtˌpɔrɪŋ',
 'arousal':'əˈraʊzəl','misleading':'mɪsˈlidɪŋ',
 'ectotherms':'ˈɛktəˌθɝmz','endotherms':'ˈɛndoʊˌθɝmz','heterotherms':'ˈhɛtəroʊˌθɝmz','homeotherms':'ˈhoʊmiəˌθɝmz','hibernating':'ˈhaɪbɚˌneɪtɪŋ','metabolically':'ˌmɛtəˈbɑlɪkli',
 'choreographically':'ˌkɔriəˈɡræfɪkli','condensers':'kənˈdɛnsɚz','cottonseeds':'ˈkɑtnˌsidz','danseur':'dɑ̃ˈsɝ',
 'digestibility':'daɪˌdʒɛstəˈbɪləti','fixity':'ˈfɪksəti','giornata':'dʒɔrˈnɑtə','indeterminacy':'ˌɪndɪˈtɝmɪnəsi',
 'indigestible':'ˌɪndaɪˈdʒɛstəbəl','mechanizing':'ˈmɛkəˌnaɪzɪŋ','micronutrients':'ˌmaɪkroʊˈnutriənts','molars':'ˈmoʊlɚz',
 'nonmetallic':'ˌnɑnməˈtælɪk','paleolithic':'ˌpeɪlioʊˈlɪθɪk','perishability':'ˌpɛrɪʃəˈbɪləti',
 'planetesimals':'ˌplænəˈtɛsəməlz','preliterate':'priˈlɪtɚət','spindles':'ˈspɪndəlz','tannin':'ˈtænɪn','unfortified':'ənˈfɔrtəˌfaɪd',
}
def _word(w):
    w = w.lower()
    if w in MANUAL: return MANUAL[w]
    ph = _C[w][0]
    syl = []  # [onset_consonants, vowel, stress, coda]
    segs = []  # list of ('C',ipa) / ('V',ipa,stress)
    for p in ph:
        m = re.match(r'([A-Z]+)(\d?)$', p); b, s = m.group(1), m.group(2)
        if b in V:
            v = V[b]
            if b == 'AH': v = 'ʌ' if s in ('1', '2') else 'ə'
            if b == 'ER' and s == '0': v = 'ɚ'
            segs.append(('V', v, s))
        else: segs.append(('C', K[b]))
    vi = [j for j, x in enumerate(segs) if x[0] == 'V']
    st = [segs[j][2] for j in vi]
    for n, s2 in enumerate(st):   # CMU 的次重音常紧贴主重音，去掉
        if s2 == '2' and ((n > 0 and st[n-1] == '1') or (n+1 < len(st) and st[n+1] == '1')):
            j = vi[n]; segs[j] = ('V', segs[j][1], '0')
    out = ''; i = 0; first = True; cons = []
    for s in segs:
        if s[0] == 'C': cons.append(s[1]); continue
        mark = 'ˈ' if s[2] == '1' else 'ˌ' if s[2] == '2' else ''
        if first:
            out += ''.join(cons); out = mark + out if mark else out
            first = False
        else:
            k = 0   # longest valid onset suffix (max 3)
            for n in range(min(3, len(cons)), 0, -1):
                if n == 1 or ''.join(cons[-n:]) in ONSETS: k = n; break
            if not cons: k = 0
            out += ''.join(cons[:len(cons) - k]) + mark + ''.join(cons[len(cons) - k:])
        out += s[1]; cons = []
    return out + ''.join(cons)
WEAK = {'a':'ə','an':'ən','of':'əv','the':'ðə','to':'tə','in':'ɪn','on':'ɑn','at':'æt','as':'æz','and':'ən','for':'fɚ','with':'wɪð','by':'baɪ','from':'frəm','or':'ɚ','have':'həv','been':'bɪn','not':'nɑt','known':'noʊn'}
def ipa(text):
    ws = re.findall(r"[A-Za-z']+", text)
    if len(ws) == 1: return _word(ws[0])
    return ' '.join(WEAK.get(w.lower()) or _word(w) for w in ws)
