**Python (pytest)**
```python
import pytest

def test_remove_duplicates():
    def remove_duplicates(lst):
        return list(set(lst))

    assert remove_duplicates([1, 2, 2, 3, 4, 4, 5]) == [1, 2, 3, 4, 5]
    assert remove_duplicates(['a', 'b', 'b', 'c']) == ['a', 'b', 'c']
    assert remove_duplicates([]) == []
    assert remove_duplicates([1]) == [1]
    assert remove_duplicates([1, 1, 1]) == [1]
```

**JavaScript (Jest)**
```javascript
describe('removeDuplicates', () => {
    it('should remove duplicates from a list', () => {
        const removeDuplicates = (lst) => [...new Set(lst)];
        expect(removeDuplicates([1, 2, 2, 3, 4, 4, 5])).toEqual([1, 2, 3, 4, 5]);
        expect(removeDuplicates(['a', 'b', 'b', 'c'])).toEqual(['a', 'b', 'c']);
        expect(removeDuplicates([])).toEqual([]);
        expect(removeDuplicates([1])).toEqual([1]);
        expect(removeDuplicates([1, 1, 1])).toEqual([1]);
    });
});
```
