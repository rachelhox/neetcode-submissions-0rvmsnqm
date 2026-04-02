class DynamicArray {
private:
    int cap;
    int* arr;
    int length;
public:

    DynamicArray(int capacity) {
        arr = new int[capacity];
        cap = capacity;
        length = 0;
    }

    int get(int i) {
        return arr[i];
    }

    void set(int i, int n) {
        arr[i] = n;
    }

    void pushback(int n) {
        if ((length + 1) > cap) {
            resize();
        }
        arr[length] = n;
        length++;
    }

    int popback() {
        length--;
        return arr[length];
    }

    void resize() {
        cap *= 2;
        int* newArr = new int[cap];
        for (int j = 0; j < length; j++) {
            newArr[j] = arr[j];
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
