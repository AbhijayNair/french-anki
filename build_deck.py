"""Build a beginner French Anki deck (.apkg).

Run:  python build_deck.py   (needs: pip install genanki)
Add your own cards to CARDS below and re-run; re-importing updates existing
cards instead of duplicating them (notes are keyed on the French text).
"""
import genanki

# (French, English, Notes, tag)
CARDS = [
    # --- Essentials & greetings ---
    ("bonjour", "hello / good morning", "Use until evening.", "greetings"),
    ("bonsoir", "good evening", "", "greetings"),
    ("salut", "hi / bye (informal)", "Friends only.", "greetings"),
    ("au revoir", "goodbye", "", "greetings"),
    ("à bientôt", "see you soon", "", "greetings"),
    ("à demain", "see you tomorrow", "", "greetings"),
    ("bonne nuit", "good night", "Said before going to bed.", "greetings"),
    ("merci", "thank you", "", "greetings"),
    ("merci beaucoup", "thank you very much", "", "greetings"),
    ("de rien", "you're welcome", "", "greetings"),
    ("s'il vous plaît", "please (formal)", "Informal: s'il te plaît", "greetings"),
    ("excusez-moi", "excuse me (formal)", "To get attention or apologise lightly.", "greetings"),
    ("pardon", "sorry / pardon", "", "greetings"),
    ("désolé(e)", "sorry", "Add -e if you are female.", "greetings"),
    ("oui", "yes", "", "greetings"),
    ("non", "no", "", "greetings"),
    ("d'accord", "okay / agreed", "", "greetings"),
    ("Comment ça va ?", "How are you?", "Short: Ça va ?", "phrases"),
    ("Ça va bien, merci.", "I'm fine, thanks.", "", "phrases"),
    ("Comment vous appelez-vous ?", "What is your name? (formal)", "Informal: Tu t'appelles comment ?", "phrases"),
    ("Je m'appelle…", "My name is…", "", "phrases"),
    ("Enchanté(e).", "Nice to meet you.", "Add -e if you are female (same sound).", "phrases"),
    ("Je ne comprends pas.", "I don't understand.", "", "phrases"),
    ("Pouvez-vous répéter, s'il vous plaît ?", "Can you repeat, please?", "", "phrases"),
    ("Parlez-vous anglais ?", "Do you speak English?", "", "phrases"),
    ("Je ne parle pas bien français.", "I don't speak French well.", "", "phrases"),
    ("Comment dit-on … en français ?", "How do you say … in French?", "", "phrases"),
    ("Je voudrais…", "I would like…", "Polite way to order or ask.", "phrases"),
    ("Où sont les toilettes ?", "Where is the bathroom?", "", "phrases"),
    ("C'est combien ?", "How much is it?", "", "phrases"),
    ("L'addition, s'il vous plaît.", "The bill, please.", "", "phrases"),
    ("Il y a…", "There is / there are…", "", "phrases"),
    ("Je suis désolé(e).", "I'm sorry.", "", "phrases"),
    ("Pas de problème.", "No problem.", "", "phrases"),

    # --- Pronouns ---
    ("je", "I", "Becomes j' before a vowel: j'aime", "pronouns"),
    ("tu", "you (informal, singular)", "", "pronouns"),
    ("il / elle", "he / she (also 'it')", "", "pronouns"),
    ("on", "one / we (informal)", "Very common in speech for 'we'. Takes il/elle verb form.", "pronouns"),
    ("nous", "we", "", "pronouns"),
    ("vous", "you (formal or plural)", "", "pronouns"),
    ("ils / elles", "they (masc. or mixed / fem.)", "", "pronouns"),

    # --- Core verbs (present tense) ---
    ("être", "to be", "je suis, tu es, il est, nous sommes, vous êtes, ils sont", "verbs"),
    ("avoir", "to have", "j'ai, tu as, il a, nous avons, vous avez, ils ont", "verbs"),
    ("aller", "to go", "je vais, tu vas, il va, nous allons, vous allez, ils vont", "verbs"),
    ("faire", "to do / to make", "je fais, tu fais, il fait, nous faisons, vous faites, ils font", "verbs"),
    ("pouvoir", "to be able to / can", "je peux, tu peux, il peut, nous pouvons, vous pouvez, ils peuvent", "verbs"),
    ("vouloir", "to want", "je veux, tu veux, il veut, nous voulons, vous voulez, ils veulent", "verbs"),
    ("devoir", "to have to / must", "je dois, tu dois, il doit, nous devons, vous devez, ils doivent", "verbs"),
    ("savoir", "to know (a fact / how to)", "je sais, tu sais, il sait, nous savons, vous savez, ils savent", "verbs"),
    ("connaître", "to know (a person / place)", "je connais, tu connais, il connaît, nous connaissons…", "verbs"),
    ("venir", "to come", "je viens, tu viens, il vient, nous venons, vous venez, ils viennent", "verbs"),
    ("prendre", "to take", "je prends, tu prends, il prend, nous prenons, vous prenez, ils prennent", "verbs"),
    ("dire", "to say / to tell", "je dis, tu dis, il dit, nous disons, vous dites, ils disent", "verbs"),
    ("voir", "to see", "je vois, tu vois, il voit, nous voyons, vous voyez, ils voient", "verbs"),
    ("parler", "to speak", "Regular -er: je parle, tu parles, il parle, nous parlons, vous parlez, ils parlent", "verbs"),
    ("aimer", "to like / to love", "Regular -er: j'aime…", "verbs"),
    ("manger", "to eat", "Regular -er, but nous mangeons", "verbs"),
    ("boire", "to drink", "je bois, tu bois, il boit, nous buvons, vous buvez, ils boivent", "verbs"),
    ("habiter", "to live (reside)", "Regular -er: j'habite à Paris", "verbs"),
    ("travailler", "to work", "Regular -er", "verbs"),
    ("comprendre", "to understand", "Like prendre: je comprends…", "verbs"),
    ("mettre", "to put / to put on", "je mets, tu mets, il met, nous mettons, vous mettez, ils mettent", "verbs"),
    ("donner", "to give", "Regular -er", "verbs"),
    ("trouver", "to find", "Regular -er", "verbs"),
    ("penser", "to think", "Regular -er", "verbs"),
    ("partir", "to leave", "je pars, tu pars, il part, nous partons, vous partez, ils partent", "verbs"),
    ("acheter", "to buy", "j'achète, nous achetons", "verbs"),
    ("attendre", "to wait (for)", "Regular -re: j'attends, il attend, nous attendons", "verbs"),
    ("écouter", "to listen (to)", "Regular -er", "verbs"),
    ("regarder", "to watch / to look at", "Regular -er", "verbs"),
    ("lire", "to read", "je lis, tu lis, il lit, nous lisons, vous lisez, ils lisent", "verbs"),
    ("écrire", "to write", "j'écris, il écrit, nous écrivons, ils écrivent", "verbs"),

    # --- Question words ---
    ("qui", "who", "", "questions"),
    ("quoi / que", "what", "Que at the start: Que fais-tu ? Quoi at the end: Tu fais quoi ?", "questions"),
    ("où", "where", "Accent distinguishes it from ou (= or).", "questions"),
    ("quand", "when", "", "questions"),
    ("pourquoi", "why", "Answer with parce que (because).", "questions"),
    ("comment", "how", "", "questions"),
    ("combien", "how much / how many", "", "questions"),
    ("quel / quelle", "which / what", "Agrees with the noun: quel livre, quelle heure", "questions"),
    ("Est-ce que…", "(turns a statement into a yes/no question)", "Est-ce que tu parles français ?", "questions"),

    # --- Small but essential words ---
    ("et", "and", "", "function"),
    ("ou", "or", "", "function"),
    ("mais", "but", "", "function"),
    ("parce que", "because", "", "function"),
    ("avec", "with", "", "function"),
    ("sans", "without", "", "function"),
    ("pour", "for / in order to", "", "function"),
    ("dans", "in / inside", "", "function"),
    ("sur", "on", "", "function"),
    ("sous", "under", "", "function"),
    ("chez", "at (someone's place)", "chez moi = at my place", "function"),
    ("très", "very", "", "function"),
    ("beaucoup", "a lot / much / many", "", "function"),
    ("un peu", "a little", "", "function"),
    ("aussi", "also / too", "", "function"),
    ("toujours", "always / still", "", "function"),
    ("jamais", "never", "Used with ne: je ne mange jamais…", "function"),
    ("maintenant", "now", "", "function"),
    ("ici", "here", "", "function"),
    ("là", "there", "", "function"),
    ("bien", "well / good", "", "function"),
    ("ne … pas", "not (negation)", "Wraps the verb: je ne parle pas. In speech, ne is often dropped.", "function"),

    # --- Time ---
    ("aujourd'hui", "today", "", "time"),
    ("demain", "tomorrow", "", "time"),
    ("hier", "yesterday", "", "time"),
    ("le matin", "the morning", "", "time"),
    ("l'après-midi (m.)", "the afternoon", "", "time"),
    ("le soir", "the evening", "", "time"),
    ("la semaine", "the week", "", "time"),
    ("le mois", "the month", "", "time"),
    ("l'an (m.) / l'année (f.)", "the year", "", "time"),
    ("Quelle heure est-il ?", "What time is it?", "Il est trois heures. = It's three o'clock.", "time"),
    ("lundi", "Monday", "Days and months are not capitalised in French.", "days"),
    ("mardi", "Tuesday", "", "days"),
    ("mercredi", "Wednesday", "", "days"),
    ("jeudi", "Thursday", "", "days"),
    ("vendredi", "Friday", "", "days"),
    ("samedi", "Saturday", "", "days"),
    ("dimanche", "Sunday", "", "days"),
    ("janvier", "January", "", "months"),
    ("février", "February", "", "months"),
    ("mars", "March", "", "months"),
    ("avril", "April", "", "months"),
    ("mai", "May", "", "months"),
    ("juin", "June", "", "months"),
    ("juillet", "July", "", "months"),
    ("août", "August", "", "months"),
    ("septembre", "September", "", "months"),
    ("octobre", "October", "", "months"),
    ("novembre", "November", "", "months"),
    ("décembre", "December", "", "months"),

    # --- Numbers ---
    ("zéro", "0", "", "numbers"),
    ("un / une", "1", "", "numbers"),
    ("deux", "2", "", "numbers"),
    ("trois", "3", "", "numbers"),
    ("quatre", "4", "", "numbers"),
    ("cinq", "5", "", "numbers"),
    ("six", "6", "", "numbers"),
    ("sept", "7", "The p is silent.", "numbers"),
    ("huit", "8", "", "numbers"),
    ("neuf", "9", "", "numbers"),
    ("dix", "10", "", "numbers"),
    ("onze", "11", "", "numbers"),
    ("douze", "12", "", "numbers"),
    ("treize", "13", "", "numbers"),
    ("quatorze", "14", "", "numbers"),
    ("quinze", "15", "", "numbers"),
    ("seize", "16", "", "numbers"),
    ("dix-sept", "17", "", "numbers"),
    ("dix-huit", "18", "", "numbers"),
    ("dix-neuf", "19", "", "numbers"),
    ("vingt", "20", "", "numbers"),
    ("trente", "30", "", "numbers"),
    ("quarante", "40", "", "numbers"),
    ("cinquante", "50", "", "numbers"),
    ("soixante", "60", "", "numbers"),
    ("soixante-dix", "70", "Literally 60+10. (Belgium/Switzerland: septante)", "numbers"),
    ("quatre-vingts", "80", "Literally 4×20.", "numbers"),
    ("quatre-vingt-dix", "90", "Literally 4×20+10. (Belgium/Switzerland: nonante)", "numbers"),
    ("cent", "100", "", "numbers"),
    ("mille", "1000", "", "numbers"),

    # --- Colours ---
    ("rouge", "red", "", "colours"),
    ("bleu(e)", "blue", "", "colours"),
    ("vert(e)", "green", "", "colours"),
    ("jaune", "yellow", "", "colours"),
    ("noir(e)", "black", "", "colours"),
    ("blanc / blanche", "white", "", "colours"),
    ("gris(e)", "grey", "", "colours"),
    ("orange", "orange", "Doesn't change for gender/plural.", "colours"),

    # --- Common adjectives ---
    ("grand(e)", "big / tall", "Goes before the noun: un grand homme", "adjectives"),
    ("petit(e)", "small / little", "Goes before the noun.", "adjectives"),
    ("bon / bonne", "good", "Goes before the noun.", "adjectives"),
    ("mauvais(e)", "bad", "", "adjectives"),
    ("beau / belle", "beautiful / handsome", "bel before a masc. vowel: un bel homme", "adjectives"),
    ("nouveau / nouvelle", "new", "", "adjectives"),
    ("vieux / vieille", "old", "", "adjectives"),
    ("jeune", "young", "", "adjectives"),
    ("chaud(e)", "hot / warm", "", "adjectives"),
    ("froid(e)", "cold", "", "adjectives"),
    ("facile", "easy", "", "adjectives"),
    ("difficile", "difficult", "", "adjectives"),
    ("content(e)", "happy / pleased", "", "adjectives"),
    ("fatigué(e)", "tired", "", "adjectives"),

    # --- Nouns (learn the article with the noun!) ---
    ("l'homme (m.)", "the man", "", "nouns people"),
    ("la femme", "the woman / the wife", "", "nouns people"),
    ("l'enfant (m./f.)", "the child", "", "nouns people"),
    ("l'ami (m.) / l'amie (f.)", "the friend", "", "nouns people"),
    ("la famille", "the family", "", "nouns people"),
    ("le père", "the father", "", "nouns people"),
    ("la mère", "the mother", "", "nouns people"),
    ("le frère", "the brother", "", "nouns people"),
    ("la sœur", "the sister", "", "nouns people"),
    ("la maison", "the house", "à la maison = at home", "nouns places"),
    ("la ville", "the city / town", "", "nouns places"),
    ("la rue", "the street", "", "nouns places"),
    ("l'école (f.)", "the school", "", "nouns places"),
    ("le travail", "work / the job", "", "nouns places"),
    ("le magasin", "the shop", "", "nouns places"),
    ("le restaurant", "the restaurant", "", "nouns places"),
    ("la gare", "the train station", "", "nouns places"),
    ("l'hôtel (m.)", "the hotel", "", "nouns places"),
    ("la chambre", "the bedroom / hotel room", "", "nouns places"),
    ("le pain", "bread", "", "nouns food"),
    ("l'eau (f.)", "water", "", "nouns food"),
    ("le café", "coffee / café", "", "nouns food"),
    ("le thé", "tea", "", "nouns food"),
    ("le vin", "wine", "", "nouns food"),
    ("le fromage", "cheese", "", "nouns food"),
    ("la pomme", "the apple", "", "nouns food"),
    ("la viande", "meat", "", "nouns food"),
    ("le poulet", "chicken", "", "nouns food"),
    ("le poisson", "fish", "", "nouns food"),
    ("le livre", "the book", "", "nouns things"),
    ("la voiture", "the car", "", "nouns things"),
    ("le téléphone", "the phone", "", "nouns things"),
    ("l'argent (m.)", "money", "Also means silver.", "nouns things"),
    ("la table", "the table", "", "nouns things"),
    ("la porte", "the door", "", "nouns things"),
    ("le jour", "the day", "", "nouns things"),
    ("le temps", "time / weather", "Quel temps fait-il ? = What's the weather like?", "nouns things"),
    ("la chose", "the thing", "", "nouns things"),
]

MODEL = genanki.Model(
    1607392319,
    "French Basic (both directions, TTS)",
    fields=[{"name": "French"}, {"name": "English"}, {"name": "Notes"}],
    templates=[
        {
            "name": "French → English",
            "qfmt": '<div class="fr">{{French}}</div>{{tts fr_FR:French}}',
            "afmt": '{{FrontSide}}<hr id="answer"><div class="en">{{English}}</div>'
                    '{{#Notes}}<div class="notes">{{Notes}}</div>{{/Notes}}',
        },
        {
            "name": "English → French",
            "qfmt": '<div class="en">{{English}}</div><div class="hint">in French?</div>',
            "afmt": '{{FrontSide}}<hr id="answer"><div class="fr">{{French}}</div>{{tts fr_FR:French}}'
                    '{{#Notes}}<div class="notes">{{Notes}}</div>{{/Notes}}',
        },
    ],
    css="""
.card { font-family: -apple-system, "Segoe UI", sans-serif; text-align: center; padding: 20px; }
.fr { font-size: 34px; color: #1f4e9c; }
.en { font-size: 26px; }
.hint { font-size: 14px; color: #888; margin-top: 8px; }
.notes { font-size: 16px; color: #666; margin-top: 18px; line-height: 1.5; }
.nightMode .fr { color: #8db4ff; }
.nightMode .notes, .nightMode .hint { color: #aaa; }
""",
)


class FrenchNote(genanki.Note):
    @property
    def guid(self):
        return genanki.guid_for(self.fields[0])


def main():
    deck = genanki.Deck(2059400110, "French::01 Beginner Core")
    seen = set()
    for fr, en, notes, tag in CARDS:
        assert fr not in seen, f"duplicate: {fr}"
        seen.add(fr)
        deck.add_note(FrenchNote(model=MODEL, fields=[fr, en, notes],
                                 tags=["french::" + tag.replace(" ", "::")]))
    out = "French_Beginner_Core.apkg"
    genanki.Package(deck).write_to_file(out)
    print(f"Wrote {out}: {len(CARDS)} notes → {2 * len(CARDS)} cards")


if __name__ == "__main__":
    main()
