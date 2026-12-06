+++
title = "GetNumAnimations"
api_version = "101051"
category = "General"
+++

# GetNumAnimations

Returns the number of animations attached to the timeline or animation object.

## Signature

```lua
GetNumAnimations()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numAnimations | integer | The number of animations. |

## Example

```lua
local numAnimations = timeline:GetNumAnimations()
for i = 1, numAnimations do
    local animation = timeline:GetAnimation(i)
    animation:SetAnimatedControl(self.childContainer)
end
