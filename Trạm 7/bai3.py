def make_profile(name, **info):
    profile= {"name":name}
    profile.update(info)
    print(profile)
    print(len(info))
    return profile

make_profile("An",age=20,city="Hue")