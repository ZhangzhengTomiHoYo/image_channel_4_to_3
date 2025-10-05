from PIL import Image
import numpy as np
import torchvision.transforms.functional as tf

# RGBA -> RGB
if __name__ == '__main__':
    f_path = './original.png'
    img = Image.open(f_path)

    # Pillow Image对象
    print(img.size, img.mode)  # (宽, 高), 模式


    # Attempt1: failed! 转为结果为黑底
    print('Attempt1: failed! 转为结果为黑底')
    if img.mode == 'RGBA':
        img_failed = img.convert('RGB')
        # img_failed_np for debug
        img_failed_np = np.array(img_failed)
        print(img_failed_np.shape)  # (高, 宽, 通道数)
    img_failed.save('./processed_failed_1.png')

    # Attempt2: failed! 转为结果为黑底 
    print('Attempt2: failed! 转为结果为黑底')
    img_np = np.array(img)
    print(img_np.shape)  # (高, 宽, 通道数)
    img_failed2 = img_np[:, :, :3] 
    img_failed2 = Image.fromarray(img_failed2)
    img_failed2.save('./processed_failed_2.png')

    # Attempt3: failed! 转为结果为黑底 
    print('Attempt3: failed! 转为结果为黑底')
    img_tensor = tf.to_tensor(img)[:3, :, :]
    img_tensor = img_tensor.permute(1, 2, 0)  # (C, H, W) -> (H, W, C)
    img_tensor = (img_tensor * 255).byte()
    img_failed3 = Image.fromarray(img_tensor.numpy())
    img_failed3.save('./processed_failed_3.png')

    # Attempt4: success! 转为结果为白底
    img_4 = np.array(img)[:, :, :3]
    print('img_4:',img_4.shape)  # (通道数, 高, 宽)
    for channel in range(3):
        for height in range(img_4.shape[0]):
            for width in range(img_4.shape[1]):
                if img_4[height, width, channel] == 0:
                    img_4[height, width, channel] = 255
    img_success = Image.fromarray(img_4)
    img_success.save('./processed_success.png')
    print('Attempt4: success! 转为结果为白底 ')
    # 但是效果非常的差 唯一慰藉的是 可以很好地看到边缘的走样