class Node {
public:
    int key;
    int val;
    Node* left;
    Node* right;

    Node(int key, int val) {
        this->key = key;
        this->val = val;
        this->left = nullptr;
        this->right = nullptr;
    }
};

class TreeMap {

public:
    Node* root;

    TreeMap() {
        this->root = nullptr;
    }

    void insert(int key, int val) {
        Node* newNode = new Node(key, val);
        if (root == nullptr) {
            root = newNode;
            return;
        }
        Node* cur = root;
        while (true) {
            if (newNode->key < cur->key) {
                if (cur->left == nullptr) {
                    cur->left = newNode;
                    break;
                }
                cur = cur->left;
            } else if (newNode->key > cur->key) {
                if (cur->right == nullptr) {
                    cur->right = newNode;
                    break;
                }
                cur = cur->right;
            } else {
                cur->val = val;
                delete newNode;
                break;
            }
        }

    }

    int get(int key) {
        // might not be needed if root == nullptr doesn't throw err:
        // if (root == nullptr) {
        //     return -1;
        // }
        Node* cur = root;
        while (cur) {
            if (key < cur->key) {
                cur = cur->left;
            } else if (key > cur->key) {
                cur = cur->right;
            } else {
                return cur->val;
            }
        }
        return -1;

    }

    Node* findMin(Node* node) {
        Node* cur = node;
        while (cur && cur->left) {
            cur = cur->left;
        }
        return cur;
    }

    int getMin() {
        Node* res = findMin(root);
        return (res != nullptr) ? res->val : -1;
    }

    int getMax() {
        Node* cur = root;
        while (cur && cur->right) {
            cur = cur->right;
        }
        return (cur != nullptr) ? cur->val : -1;

    }

    Node* removeHelper(int key, Node* node) {
        if (node == nullptr) {
            return nullptr;
        }
        Node* cur = node;
        if (key < cur->key) {
            cur->left = removeHelper(key, cur->left);
        } else if (key > cur->key) {
            cur->right = removeHelper(key, cur->right);
        } else {
            if (cur->right == nullptr) {
                return cur->left;
            } else if (cur->left == nullptr) {
                return cur->right;
            } else {
                Node* minNode = findMin(cur->right);
                cur->key = minNode->key;
                cur->val = minNode->val;
                cur->right = removeHelper(minNode->key, cur->right);
                delete minNode;
            }
        }
        return cur;
    }

    void remove(int key) {
        root = removeHelper(key, root);
    }

    void inorder(Node* node, vector<int> &arr) {
        if (node == nullptr) {
            return;
        }
        inorder(node->left, arr);
        arr.push_back(node->key);
        inorder(node->right, arr);
    }
    std::vector<int> getInorderKeys() {
        vector<int> res;
        Node* cur = root;
        inorder(cur, res);
        return res;
    }
};
