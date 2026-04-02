class Node {
public:
    Node* left;
    int val;
    Node* right;

    Node(int val, Node* left, Node* right) {
        this->val = val;
        this->left = left;
        this->right = right;
    }
};

class Deque {
public:
    Node* tail; 
    Node* head;
    Deque() {
        this->tail = new Node(-1, nullptr, nullptr);
        this->head = new Node(-1, nullptr, nullptr);
        this->tail->left = head;
        this->head->right = tail;
    }

    bool isEmpty() {
        return head->right == tail;
    }

    void append(int value) {
        Node* newNode = new Node(value, nullptr, nullptr);
        Node* prev = tail->left;
        prev->right = newNode;
        tail->left = newNode;
        newNode->left = prev;
        newNode->right = tail;
        
    }

    void appendleft(int value) {
        Node* newNode = new Node(value, nullptr, nullptr);
        Node* nxt = head->right;
        head->right = newNode;
        nxt->left = newNode;
        newNode->left = head;
        newNode->right = nxt;
    }

    int pop() {
        if (isEmpty()) {
            return -1;
        }
        Node* toDelete = tail->left;
        Node* prev = tail->left->left;
        tail->left = prev;
        prev->right = tail;
        int res = toDelete->val;
        delete toDelete;
        return res;
    }

    int popleft() {
        if (isEmpty()) {
            return -1;
        }
        Node* toDelete = head->right;
        Node* nxt = head->right->right;
        head->right = nxt;
        nxt->left = head;
        int res = toDelete->val;
        delete toDelete;
        return res;
    }
};
