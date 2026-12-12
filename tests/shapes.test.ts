import test from 'node:test'
import assert from 'node:assert/strict'
import {getTargetsInShape,footprint} from '../src/game/AttackShapes.ts'
const o={x:0,y:0}, aim={x:8,y:0}, a={x:8,y:1}, b={x:8,y:6}, back={x:-3,y:0}, edge={x:10,y:1}
const all=[aim,a,b,back,edge]
test('line is rectangular, cone is directional and radial',()=>{
  assert.deepEqual(getTargetsInShape(o,aim,{shape:'line',range:10,width:2},all),[aim,a,edge])
  assert.deepEqual(getTargetsInShape(o,aim,{shape:'cone',range:10,angle:Math.PI/2},all),[aim,a,b])
  assert.equal(footprint(o,aim,{shape:'cone',range:10}).contains(back),false)
})
test('circles, single and multi use their own centers and limits',()=>{
  assert.deepEqual(getTargetsInShape(o,aim,{shape:'circleTarget',range:10,splash:3},all),[aim,a,edge])
  assert.deepEqual(getTargetsInShape(o,aim,{shape:'circleSelf',range:10},all),[aim,a,b,back])
  assert.deepEqual(getTargetsInShape(o,aim,{shape:'single',range:10},all),[aim])
  assert.deepEqual(getTargetsInShape(o,aim,{shape:'multi',range:10,count:2},all),[aim,a])
})
