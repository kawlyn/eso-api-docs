+++
title = "GetDeathRecapHintInfo"
api_version = "101051"
category = "General"
+++

# GetDeathRecapHintInfo

Retrieves the text and importance level of a specific death recap hint based on the provided index.

## Signature

```lua
GetDeathRecapHintInfo(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the death recap hint to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| text | string | The text of the death recap hint. |
| importance | [DeathRecapHintImportance|#DeathRecapHintImportance] | The importance level of the death recap hint. |

## Example

```lua
for i = 1, numHints do
    local hintText, hintImportance = GetDeathRecapHintInfo(i)
    if(hintImportance == DEATH_RECAP_HINT_IMPORTANCE_EXCLUSIVE) then
        table.insert(exclusiveHints, hintText)
    elseif(hintImportance == DEATH_RECAP_HINT_IMPORTANCE_ALWAYS_INCLUDE) then
        table.insert(alwaysShowHints, hintText)
    end
end
