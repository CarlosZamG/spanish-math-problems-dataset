import io
import numpy as np
from sklearn.model_selection import train_test_split
from src.preprocessing import load_preprocessed_dataset
import tensorflow as tf



if __name__ == "__main__":

    new_abstract, new_proba, new_real, new_complex = load_preprocessed_dataset()
    y = [0 for p in new_abstract] + [1 for p in new_proba] + [2 for p in new_real] + [3 for p in new_complex]
    all_problems = new_abstract + new_proba + new_real + new_complex
    N_CLASS = 4

    X_train_simple, X_test_simple, y_train_simple, y_test_simple = train_test_split(all_problems, y,
                                                    test_size = 0.2, random_state=42)
    
    X_train = tf.convert_to_tensor(X_train_simple)
    X_test = tf.convert_to_tensor(X_test_simple)
    y_train = tf.convert_to_tensor(y_train_simple)
    y_test = tf.convert_to_tensor(y_test_simple)

    VOCAB_SIZE = 1100
    encoder = tf.keras.layers.TextVectorization(max_tokens = VOCAB_SIZE, standardize = None)
    encoder.adapt(X_train)
    vocab = np.array(encoder.get_vocabulary())

    model = tf.keras.Sequential([
                encoder,
                tf.keras.layers.Embedding(input_dim = len(encoder.get_vocabulary()),
                output_dim = 64,
                mask_zero = True,
                name = "embedding"),
                tf.keras.layers.Bidirectional(tf.keras.layers.LSTM(32)),
                tf.keras.layers.Dense(16, activation = "relu"),
                tf.keras.layers.Dense(N_CLASS, activation = "softmax")
    ])

    model.compile(loss = tf.keras.losses.SparseCategoricalCrossentropy(),
                optimizer = tf.keras.optimizers.Adam(),
                metrics = ["accuracy"])

    model.fit(X_train, y_train, epochs = 7)

    loss, accuracy = model.evaluate(X_test, y_test)
    print("Accuracy:", accuracy)

    weights = model.get_layer('embedding').get_weights()[0]
    out_v = io.open('vectors.tsv', 'w', encoding='utf-8')
    out_m = io.open('metadata.tsv', 'w')

    for index, word in enumerate(vocab):
        if index == 0:
            continue  # It's padding.

        vec = weights[index]
        out_v.write('\t'.join([str(x) for x in vec]) + "\n")
        out_m.write(word + "\n")
    
    out_v.close()
    out_m.close()
