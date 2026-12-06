+++
title = "GetCombinationNumNonFragmentCollectibleComponents"
api_version = "101051"
category = "Collectibles"
+++

# GetCombinationNumNonFragmentCollectibleComponents

Returns the number of collectible components in a combination that are not fragments.

## Signature

```lua
GetCombinationNumNonFragmentCollectibleComponents(*integer* _combinationId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| combinationId | integer | The ID of the combination to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numNonFragmentCollectibleComponents | integer | The number of non-fragment collectible components in the combination. |

## Example

```lua
local count = GetCombinationNumNonFragmentCollectibleComponents(combinationId)
if count > 0 then
    -- Handle combination logic
end
