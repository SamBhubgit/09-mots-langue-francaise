#### Imports et définition des variables globales
"""
Ce programme permet de manipuler les mots de la langue française.
"""
import random

FILENAME = "corpus.txt"
ALPHABET = list("abcdefghijklmnopqrstuvwxyz")
VOYELLES = list("aeiouy")
CONSONNES = list("bcdfghjklmnpqrstvwxz")

#### Fonctions secondaires

def read_data(filename):
    """retourne le contenu du fichier <filename>

    Args:
        filename (str): nom du fichier à lire

    Returns:
        list: le contenu du fichier (1 list par ligne)
    """
    donnees=[]
    with open(filename,mode="r",encoding="utf8") as f:
        for i in f:
            donnees.append(i.strip())
    return donnees


def ensemble_mots(filename):
    """retourne les mots contenus dans filename

    Args:
        filename (str): nom du fichier

    Returns:
        list: la liste des mots
    """
    donnees=set()
    with open(filename,mode="r",encoding="utf8") as f:
        for i in f:
            donnees.add(i.strip())
    return donnees


def mots_de_n_lettres(mots, n):
    """retourne le sous ensemble des mots de n lettres

    Args:
        mots (set): ensemble de mots
        n (int): nombre de lettres

    Returns:
        set: sous ensemble des mots de n lettres
    """
    liste=set()
    for i in mots:
        if len(i)==n:
            liste.add(i)
    return liste


def mots_avec(mots, s):
    """retourne le sous ensemble des mots incluant la lettre l

    Args:
        mots (set): ensemble de mots
        s (str): chaine de caractères à inclure

    Returns:
        set: sous ensemble des mots incluant la chaine de caractères s
    """
    liste=set()
    for mot in mots:
        if s in mot:
            liste.add(mot)
    return liste


def cherche1(mots, start, stop, n):
    """retourne le sous ensemble des mots de n lettres commençant par start et finissant par stop

    Args:
        mots (set): ensemble de mots
        start (str): première lettre
        stop (str): dernière lettre
        n (int): nombre de lettres

    Returns:
        set: sous ensemble des mots de n lettres commençant par start et finissant par stop
    """
    liste=mots_de_n_lettres(mots, n)
    liste_finale=set()
    for mot in liste:
        if mot.startswith(start) and mot.endswith(stop):
            liste_finale.add(mot)
    return liste_finale

def cherche2(mots,lstart,lmid,lstop,nmin,nmax):
    """effectue une recherche complexe dans un ensemble de mots

    Args:
        mots (set): ensemble de mots
        lstart (list): liste des préfixes
        lmid (list): liste des chaines de caractères intermédiaires
        lstop (list): liste des suffixes
        nmin (int): nombre de lettres minimum
        nmax (int): nombre de lettres maximum

    Returns:
        set: retourne le sous ensemble des mots commençant par une chaine présente dans lstart,
            contenant une chaine présente dans lmid et finissant par une chaine présente dans lstop,
            avec un nombre de lettres entre nmin et nmax
    """
    liste_pre=set()
    liste_suf=set()
    liste_mid=set()
    liste_finale=set()
    for mot in mots:
        for pre in lstart:
            if mot.startswith(pre):
                liste_pre.add(mot)

        for suf in lstop:
            if mot.endswith(suf):
                liste_suf.add(mot)

        for mid in lmid:
            pos = mot.find(mid)
            if pos > 0 and pos + len(mid) < len(mot):
                liste_mid.add(mot)

    liste_pre_suf_mid=liste_pre & liste_suf & liste_mid

    for mot in liste_pre_suf_mid:
        if len(mot)<=nmax and len(mot)>=nmin:
            liste_finale.add(mot)

    return liste_finale

def main():
    """
    #Cette fonction permet d'effectuer des tests sur les différentes fonctions écrites
    """
    mots=read_data(FILENAME)
    print( [ mots[i] for i in [24499, 28281, 57305, 118091, 199316, 223435, 336455] ])
    #['bachi-bouzouks','bayadères','coloquintes','ectoplasmes','macchabées','oryctéropes','zouaves']
    print([mt for mt in["chronophage","procrastinateur","dangerosité","gratifiant"]if mt in mots])
    # ['dangerosité', 'gratifiant']
    m7 = mots_de_n_lettres(mots, 7)
    print(len(m7))
    # # 27945 mots de 7 lettres
    print( random.sample(list(m7), 5))
    mk = mots_avec(mots, 'k')
    print(len(mk))
    # # 1621 mots contenant un k
    print( random.sample(list(mk), 5))
    m7k = m7 & mk
    print(len(m7k))
    # 180 mots de 7 lettres contenant un k
    mw = mots_avec(mots, 'w')
    mkw = mk & mw
    print(len(mkw))
    # 32 mots contenant un k ET un w
    mz = mots_avec(mots, 'z')
    print(len(mz))
    # 35177 mots contenant un z
    m_z = { mot for mot in mz if mot.startswith('z')}
    print(len(m_z))
    # 796 mots commençant par z
    mz_ = { mot for mot in mz if mot.endswith('z')}
    print(len(mz_))
    # 33118 mots terminant par z
    mznt = mz - m_z - mz_
    print(len(mznt))
    # print()
    # # 1330 mots avec z en position non terminale
    print(m_z & mz_)
    print(mznt&mk)
    m_k = { mot for mot in mk if mot.startswith('k')}
    print(len(m_k))
    # 491 mots commençant par k
    mk_ = { mot for mot in mk if mot.endswith('k')}
    print(len(mk_))
    # 84 mots terminant par k
    mknt = mk - m_k - mk_
    print(len(mknt))
    # print()
    # 1052 mots avec k en position non terminale
    print(mknt&mz)

if __name__ == "__main__":
    main()
