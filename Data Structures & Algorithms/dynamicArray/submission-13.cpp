class DynamicArray {
public:

    int* arr;
    int cap;
    int size;

    DynamicArray(int capacity) {
        cap = capacity;
        size = 0;
        arr = new int[cap];
    }

    int get(int i) {
        return arr[i];
    }

    void set(int i, int n) {
        arr[i] = n;

    }

    void pushback(int n) {
        if (size == cap) {
            resize();
        }
        arr[size] = n;
        size += 1;
    }

    int popback() {
        size -= 1;
        return arr[size];
    }

    void resize() {
        int* newArr;
        newArr = new int[cap * 2];
        for (int i = 0; i < cap; i++) {
            newArr[i] = arr[i];
        }
        delete[] arr;
        arr = newArr;
        cap *= 2;
    
    }

    int getSize() {
        return size;

    }

    int getCapacity() {
        return cap;

    }
};
