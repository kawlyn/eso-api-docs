+++
title = "LogHUDEditorSession"
api_version = "101051"
category = "General"
+++

# LogHUDEditorSession

Logs the HUD editor session state, including the count of non-default elements and the change in that count.

## Signature

```lua
LogHUDEditorSession(*integer* _numNonDefaultElements_, *integer* _delta_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| numNonDefaultElements | integer | The current number of non-default elements. |
| delta | integer | The difference between the current and previous count of non-default elements. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local nonDefaultElements = self:GetNonDefaultElements()
if not ZO_AreEqualSets(nonDefaultElements, self.nonDefaultElementsOnEditorShown) then
    local numNonDefault = NonContiguousCount(nonDefaultElements)
    local delta = numNonDefault - NonContiguousCount(self.nonDefaultElementsOnEditorShown)
    LogHUDEditorSession(numNonDefault, delta)
end
