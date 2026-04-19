'''
to visualize training features
'''
import cv2, os

def get_features(out):
    '''
    assume out size to be (B,C,H,W)
    '''
    B,C,H,W = out.shape
    features = []
    for i in range(C):
        feature = out[0,i,:,:]
        features.append(feature)
    return features

def vis(features, vis_folder):
    for i in range(len(features)):
        filename = f'{vis_folder}/channel_{i}.jpg'
        cv2.imwrite(filename, features[i].numpy())