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
        int i = -1;
        ListNode* cur = head;
        while (cur) {
            if (i == index) {
                return cur->val;
            }
            cur = cur->nxt;
            i++;
        }
        return -1;

    }

    void insertHead(int val) {
        ListNode* nxt = head->nxt;
        ListNode* newNode = new ListNode(val, nullptr);
        head->nxt = newNode;
        newNode->nxt = nxt;


        
    }
    
    void insertTail(int val) {
        ListNode* cur = head;
        while (cur && cur->nxt) {
            cur = cur->nxt;
        }
        ListNode* newNode = new ListNode(val, nullptr);
        cur->nxt = newNode;

    }

    bool remove(int index) {
        int i = 0;
        ListNode* cur = head;
        while (cur && cur->nxt) {
            if (i == index) {
                ListNode* save = cur->nxt;
                cur->nxt = cur->nxt->nxt;
                delete save;
                return true;
            }
            cur = cur->nxt;
            i++;
        }
        return false;
        
    }

    vector<int> getValues() {
        vector<int> res;
        ListNode* cur = head->nxt;
        while (cur) {
            res.push_back(cur->val);
            cur = cur->nxt;
        }
        return res;
        
    }
};
