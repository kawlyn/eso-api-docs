+++
title = "GetNumFishingLures"
api_version = "101051"
category = "General"
+++

# GetNumFishingLures

Returns the total number of fishing lures available.

## Signature

```lua
GetNumFishingLures()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numLures | integer | The total number of fishing lures. |

## Example

```lua
for i=1, GetNumFishingLures() do
    local name, icon, stack = GetFishingLureInfo(i)
    if stack > 0 then
        self.menu:AddEntry(zo_strformat(SI_TOOLTIP_ITEM_NAME, name), icon, icon, function() SetFishingLure(i) end, i)
    else
        -- ...
    end
end
