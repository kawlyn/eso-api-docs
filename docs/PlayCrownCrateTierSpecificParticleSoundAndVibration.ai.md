+++
title = "PlayCrownCrateTierSpecificParticleSoundAndVibration"
api_version = "101051"
category = "General"
+++

# PlayCrownCrateTierSpecificParticleSoundAndVibration

Plays a sound and vibration for a specific particle effect associated with a crown crate tier.

## Signature

```lua
PlayCrownCrateTierSpecificParticleSoundAndVibration(*integer* _crownCrateTierId_, *[CrownCrateTierParticleEffects|#CrownCrateTierParticleEffects]* _crownCrateTierParticleEffects_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| crownCrateTierId | integer | The ID of the crown crate tier. |
| crownCrateTierParticleEffects | [CrownCrateTierParticleEffects|#CrownCrateTierParticleEffects] | The particle effects to play. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local crateTierId = 1
local particleEffects = CROWN_CRATE_TIER_PARTICLE_EFFECTS.SPIN
PlayCrownCrateTierSpecificParticleSoundAndVibration(crateTierId, particleEffects)
