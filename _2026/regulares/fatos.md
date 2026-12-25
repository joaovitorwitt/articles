# Fatos do artigo

| fato | link | trecho da fonte |
|---|---|---|
| Kleene, relatório RAND de 1951, pergunta a que tipos de eventos um autômato finito responde | https://www.rand.org/pubs/research_memoranda/RM704.html | "To what kinds of events can any finite automaton respond by assuming one of certain states?" |
| Kleene passou o verão de 1951 na RAND e achou uma caracterização importante dos autômatos finitos | https://mathshistory.st-andrews.ac.uk/Biographies/Kleene/ | "He spent the summer of 1951 at the RAND Corporation and discovered an important characterisation of finite automata." |
| Expressões regulares nasceram com teóricos como modelo simples; Thompson as levou aos programadores no editor QED (CTSS) | https://swtch.com/~rsc/regexp/regexp1.html | "They were originally developed by theorists as a simple computational model, but Ken Thompson introduced them to programmers in his implementation of the text editor QED for CTSS." |
| No fim dos anos 1970 as expressões regulares estavam em ed, sed, grep, egrep, awk e lex | https://swtch.com/~rsc/regexp/regexp1.html | "By the late 1970s, regular expressions were a key feature of the Unix landscape, in tools such as ed, sed, grep, egrep, awk, and lex." |
| O método de traduzir expressão em autômato foi descrito por Thompson no CACM de 1968 | https://swtch.com/~rsc/regexp/regexp1.html | "The method described here was first described by Thompson in his 1968 CACM paper." |
| DFAs, NFAs e expressões regulares têm o mesmo poder | https://swtch.com/~rsc/regexp/regexp1.html | "DFAs are also equivalent in power to NFAs and regular expressions" |
| Perl leva mais de 60 s para casar a?^n a^n com a^n, n = 29; o NFA de Thompson, 20 µs | https://swtch.com/~rsc/regexp/regexp1.html | "Perl requires over sixty seconds to match a 29-character string. ... requires twenty microseconds" |
| No pior caso o backtracking visita exponencialmente muitos caminhos; a simulação por conjunto de estados é linear | https://swtch.com/~rsc/regexp/regexp1.html | "in the worst case, there can be exponentially many possible execution paths"; "arbitrarily large input strings can be processed in linear time" |
| Expressões com referência anterior (backreference) não são expressões regulares no sentido teórico | https://swtch.com/~rsc/regexp/regexp1.html | "regular expressions with backreferences are not regular expressions" |
| `+` é uma ou mais repetições; `?` é zero ou uma; `.` é qualquer caractere menos a quebra de linha | https://docs.python.org/3/library/re.html | "ab+ will match 'a' followed by any non-zero number of 'b's"; "match 0 or 1 repetitions"; "this matches any character except a newline" |
| `re.fullmatch` exige que a string inteira case | https://docs.python.org/3/library/re.html | "If the whole string matches the regular expression pattern, return a corresponding Match." |
| Quantificadores `*`, `+`, `?` são gulosos (casam o máximo) | https://docs.python.org/3/library/re.html | "The '*', '+', and '?' quantifiers are all greedy; they match as much text as possible." |
| Teste local, Python 3.15.2: `a?`×n seguido de `a`×n contra `a`×n leva 0,043 s com n = 20 e 0,19 s com n = 22 | medição própria (verificacoes.py) | tempo dobra a cada acréscimo de 1 em n |
| Sipser, cap. 1: operações regulares (1.2), expressões regulares (1.3), linguagens não regulares e lema do bombeamento (1.4) | livro, sumário | sumário: "As operações regulares", "1.3 Expressões regulares", "1.4 Linguagens não-regulares", "O lema do bombeamento para linguagens regulares" |
