import random
import json



with open("/Users/sylvielausier/Documents/wdrp-manimation/word_gen.txt") as f:
    text = f.read()


def build_model(source, state_size):
    '''
    Given a corpus and a state size, build a Markov chain.
    '''
    source = source.split()
    model = {}
    # print("this is the length of the source ", len(source))
    for i in range(state_size, len(source)):
        current_word = source[i]
        previous_words = ' '.join(source[i-state_size:i])
        if previous_words in model:
            model[previous_words].append(current_word)
        else:
            model[previous_words] = [current_word]

    # with open('markov_model.json', 'w') as f:
    #     json.dump(model, f)

    return model



def generate_text(model, state_size, min_length):
    '''
    Consume a Markov chain model (make sure to specify the <state_size> used)
    to generate text that is at least <min_length> size long.
    '''
    def get_new_starter():
        return random.choice([s.split(' ') for s in model.keys() if s[0].isupper()])
    text = get_new_starter()
    # print(text)

    i = state_size
    while True:
        key = ' '.join(text[i-state_size:i])
        # print("this is the key ", key)
        if key not in model:
            text += get_new_starter()
            i += 1
            continue

        next_word = random.choice(model[key])
        # print("this is the next word ", next_word)
        text.append(next_word)
        i += 1
        if i >= min_length and text[-1][-1] == '.':
            break
    return ' '.join(text)

for i in range(1, 10000):
    # print(generate_text(build_model(text, 2), 2, 3))
    if (generate_text(build_model(text, 2),2,3) not in text):
        print(generate_text(build_model(text, 2),2,3))

# print(generate_text(build_model(text, 2),2,3))
# print(type(build_model(text, 2)))