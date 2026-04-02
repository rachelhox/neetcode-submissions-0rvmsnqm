class ListNode {
public:
    int val;
    ListNode* nxt;

    ListNode(int val, ListNode* nxt) {
        this->val = val;
        this->nxt = nxt;
    }
};

class LinkedList {
public:
    ListNode* head;

    LinkedList() {
        this->head = new ListNode(-1, nullptr);
    }

    int get(int index) {
        int n = 0;
        ListNode* curr = head;
        while (curr) {
            if ((n - 1) == index) {
                return curr->val;
            }
            n++;
            curr = curr->nxt;
        }
        return -1;

    }

    void insertHead(int val) {
        ListNode* curr = head;
        ListNode* save = head->nxt;
        ListNode* node = new ListNode(val, save);
        curr->nxt = node;
    }
    
    void insertTail(int val) {
        ListNode* curr = head;
        while (curr->nxt) {
            curr = curr->nxt;
        }
        ListNode* node = new ListNode(val, nullptr);
        curr->nxt = node;
    }

    bool remove(int index) {
        int n = 0;
        ListNode* curr = head;
        while (curr && curr->nxt) {
            if (n == index) {
                ListNode* toDelete = curr->nxt;
                curr->nxt = curr->nxt->nxt;
                delete toDelete;
                return true;
            }
            curr = curr->nxt;
            n++;
        }
        return false;  
    }

    vector<int> getValues() {
        vector<int> newArr;
        ListNode* curr = head->nxt;
        while (curr) {
            newArr.push_back(curr->val);
            curr = curr->nxt;
        }
        return newArr;
        
    }
};
