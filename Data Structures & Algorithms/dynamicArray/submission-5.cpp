class DynamicArray {
private:
    int* arr;
    int length;
    int cap;
public:

    DynamicArray(int capacity) {
        this->arr = new int[capacity];
        this->length = 0;
        this->cap = capacity;
    }

    int get(int i) {
        return arr[i];
    }

    void set(int i, int n) {
        for (int j = 0; j < cap; j++) {
            if (j == i) {
                arr[i] = n;
            }
        }

    }

    void pushback(int n) {
        if (length >= cap) {
            resize();
        }
        arr[length] = n;
        length += 1;

    }

    int popback() {
        length -= 1;
        return arr[length];

    }

    void resize() {
        cap *= 2;
        int* newArr = new int[cap];
        for (int i = 0; i < length; i++) {
            newArr[i] = arr[i];
        }
        delete[] arr;
        arr = newArr;

    }

    int getSize() {
        return length;

    }

    int getCapacity() {
        return cap;

    }
};
