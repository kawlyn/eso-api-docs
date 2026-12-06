+++
title = "GetNumChampionLinksToPreallocate"
api_version = "101051"
category = "General"
+++

# GetNumChampionLinksToPreallocate

Returns the number of champion link controls to pre-allocate for performance optimization.

## Signature

```lua
GetNumChampionLinksToPreallocate()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numLinks | integer | The number of champion link controls to pre-allocate. |

## Example

```lua
for i = 1, GetNumChampionLinksToPreallocate() do
    self.starLinkControlPool:AcquireObject()
end
