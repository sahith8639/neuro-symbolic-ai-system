import PredictionForm from "./PredictionForm"
import Charts from "./Charts"
import KnowledgeGraph from "./KnowledgeGraph"
import ReasoningTree from "./reasoningtree"

function Dashboard(){

return(

<div>

<h1>Neuro-Symbolic AI Dashboard</h1>

<PredictionForm/>

<Charts/>

<KnowledgeGraph/>

<ReasoningTree/>

</div>

)

}

export default Dashboard