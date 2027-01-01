# music and sounds of this film; times come from the spoken lines
s1 = sent(1)[-1]; s3 = sent(3); s7 = sent(7)[-1]; s10 = sent(10); s14 = sent(14); w = s14[-1]; cut = E[11]+.06; run = T[12]-.18; D0 = T[12]+.42
MUSIC = [(0, s1, 'party', 132), (s1, E[11]+.02, 'sneaky', 118), (D0+1.7, T[14]-.1, 'sunny', 116), (T[14]-.1, T[15]-.05, 'calm', 92), (T[15]-.05, END-1.3, 'sunny', 120)]
FX = [('strum', .02, .4), ('ding', .5, .25, 96), ('pop', sent(0)[-1], .5), ('ding', sent(0)[-1]+.2, .3, 91)]
FX += [('flag', t, .75, i) for i, t in enumerate([s1+.05, s3[-1]+.15, E[5]-.25, E[7]-.35, E[8]-.3])]
FX += [('squeak', T[1]-.05, .4), ('slide', T[2]-.05, .25, 1, .5), ('alarm', s3[-1]+.02, .22, .9), ('tick', (s3[1] if len(s3) > 1 else T[3]+.8)-.05, .35, 8), ('thud', s3[-1]+.06, .8), ('squeak', T[4]-.06, .45), ('squeak', T[4]+.12, .3, 1750)]
FX += [('tick', T[5], .22, 5, .09), ('gulp', sent(5)[-1]-.12, .6), ('whoosh', E[5]-.4, .5), ('thud', E[5]-.06, .9), ('boing', T[6]-.04, .35), ('coins', s7+.05, .4), ('slide', E[7]-.3, .25, 0, .5), ('slide', T[8], .25, 1, .35), ('squeak', T[8]+.35, .35), ('squeak', T[8]+.75, .35, 1300), ('boing', T[9]-.02, .5)]
FX += [x for i, t in enumerate(s10) for x in (('flag', t, .9, i), ('whoosh', t-.28, .5, .32))]+[('alarm', s10[1]+.1, .10, .4)]
FX += [('paper', T[11]-.05, .6), ('ding', sent(11)[-1]+.1, .25, 98), ('tick', cut, .5, 7, .1), ('gulp', cut+.35, .8), ('slide', run-.02, .4, 0, .16), ('run', run+.1, .9, .75), ('boing', run+.75, .3), ('slide', D0+.15, .3, 0, .6), ('thud', D0+.85, 1.1), ('slide', D0+.55, .25, 0, .6), ('thud', D0+1.27, 1.1, 95), ('boing', D0+1.3, .4, 130)]
FX += [('pop', T[13]+.6, .6, 600), ('ring', T[13]+.72, .35, .9), ('ding', sent(13)[-1]+.25, .25, 91), ('pop', s14[1]+.1, .5), ('pop', max(s14[1]+.45, s14[1]*.45+w*.55), .5, 520), ('thud', w+.24, 1.3, 70), ('ding', w+.3, .25, 84)]
FX += [('trumpet', T[15]+.1, .35), ('ding', T[15]+.5, .2, 88), ('squeak', T[16]-.02, .3), ('knock', sent(16)[-1]+.35, .7)]
d = E[17]-T[17]+.1; FX += [x for i in range(3) for x in (('whoosh', T[17]-.1+d*(.22+.17*i), .4, .6), ('ding', T[17]+.6+d*(.22+.17*i), .2, 84+4*i))]+[('pop', T[17]-.1+d*.34, .6), ('strum', T[18]-.1, .5), ('trumpet', T[18]+.35, .18, .5), ('strum', END-1.3, .7, -1)]
