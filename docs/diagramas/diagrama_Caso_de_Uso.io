<mxfile host="app.diagrams.net" agent="Mozilla/5.0">
  <diagram id="caderneta-use-case" name="Casos de Uso - MVP + Complementares">
    <mxGraphModel dx="2077" dy="852" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="1654" pageHeight="1169" background="light-dark(#FFFFFF,#121212)" math="0" shadow="0">
      <root>
        <mxCell id="0" />
        <mxCell id="1" parent="0" />
        <mxCell id="sys-boundary" parent="1" style="rounded=0;whiteSpace=wrap;html=1;align=center;verticalAlign=top;fontSize=15;fontStyle=1;fillColor=#006666;strokeColor=#23445d;strokeWidth=2;spacingTop=10;fontColor=#FFFFFF;" value="Sistema: Caderneta Digital do Coordenador de Turno" vertex="1">
          <mxGeometry height="850" width="960" x="300" y="60" as="geometry" />
        </mxCell>
        <mxCell id="actor-direcao" parent="1" style="shape=umlActor;verticalLabelPosition=bottom;verticalAlign=top;html=1;outlineConnect=0;fontSize=12;fontStyle=1;fillColor=#e2e8f0;strokeColor=#1e293b;" value="Direcção&lt;br&gt;(Administrção)" vertex="1">
          <mxGeometry height="90" width="50" x="90" y="180" as="geometry" />
        </mxCell>
        <mxCell id="actor-coordenador" parent="1" style="shape=umlActor;verticalLabelPosition=bottom;verticalAlign=top;html=1;outlineConnect=0;fontSize=12;fontStyle=1;fillColor=#dbeafe;strokeColor=#1d4ed8;" value="Coordenador de Turno&lt;br&gt;(Actor Principal)" vertex="1">
          <mxGeometry height="90" width="50" x="90" y="520" as="geometry" />
        </mxCell>
        <mxCell id="actor-professor" parent="1" style="shape=umlActor;verticalLabelPosition=bottom;verticalAlign=top;html=1;outlineConnect=0;fontSize=12;fontStyle=1;fillColor=#E5CCFF;strokeColor=#330066;" value="Professor / Funcionário&#xa;(Acesso Restrito / Turmas)" vertex="1">
          <mxGeometry height="90" width="50" x="1440" y="340" as="geometry" />
        </mxCell>
        <mxCell id="uc-auth" parent="1" style="ellipse;whiteSpace=wrap;html=1;fontSize=12;fontStyle=1;fillColor=#dbeafe;strokeColor=#1d4ed8;strokeWidth=1.5;" value="Autenticar-se / Terminar Sessão&#xa;[RF01, MVP]" vertex="1">
          <mxGeometry height="65" width="250" x="380" y="120" as="geometry" />
        </mxCell>
        <mxCell id="uc-users" parent="1" style="ellipse;whiteSpace=wrap;html=1;fontSize=12;fillColor=#ffffff;strokeColor=#334155;" value="Gerir Utilizadores e Perfis&#xa;[RF01]" vertex="1">
          <mxGeometry height="60" width="250" x="380" y="215" as="geometry" />
        </mxCell>
        <mxCell id="uc-acad" parent="1" style="ellipse;whiteSpace=wrap;html=1;fontSize=12;fontStyle=1;fillColor=#dbeafe;strokeColor=#1d4ed8;strokeWidth=1.5;" value="Gerir Estrutura Académica&#xa;(Turnos, Cursos, Classes, Turmas) [RF02, MVP]" vertex="1">
          <mxGeometry height="70" width="270" x="380" y="305" as="geometry" />
        </mxCell>
        <mxCell id="uc-alunos" parent="1" style="ellipse;whiteSpace=wrap;html=1;fontSize=12;fontStyle=1;fillColor=#dbeafe;strokeColor=#1d4ed8;strokeWidth=1.5;" value="Gerir Alunos&#xa;[RF03, MVP]" vertex="1">
          <mxGeometry height="60" width="250" x="380" y="410" as="geometry" />
        </mxCell>
        <mxCell id="uc-ocorrencias" parent="1" style="ellipse;whiteSpace=wrap;html=1;fontSize=12;fontStyle=1;fillColor=#dbeafe;strokeColor=#1d4ed8;strokeWidth=1.5;" value="Registar Ocorrência Escolar&#xa;[RF05, MVP]" vertex="1">
          <mxGeometry height="65" width="250" x="380" y="510" as="geometry" />
        </mxCell>
        <mxCell id="uc-encarregados" parent="1" style="ellipse;whiteSpace=wrap;html=1;fontSize=12;fillColor=#ffffff;strokeColor=#334155;" value="Gerir Encarregados, Contactos e Reuniões&#xa;[RF04, RF08]" vertex="1">
          <mxGeometry height="65" width="270" x="380" y="630" as="geometry" />
        </mxCell>
        <mxCell id="uc-lembretes" parent="1" style="ellipse;whiteSpace=wrap;html=1;fontSize=12;fillColor=#ffffff;strokeColor=#334155;" value="Visualizar Lembretes Internos&#xa;[RF09]" vertex="1">
          <mxGeometry height="60" width="250" x="380" y="730" as="geometry" />
        </mxCell>
        <mxCell id="uc-relatorios" parent="1" style="ellipse;whiteSpace=wrap;html=1;fontSize=12;fillColor=#ffffff;strokeColor=#334155;" value="Consultar / Exportar Relatórios&#xa;[RF11]" vertex="1">
          <mxGeometry height="60" width="250" x="380" y="830" as="geometry" />
        </mxCell>
        <mxCell id="uc-historico" parent="1" style="ellipse;whiteSpace=wrap;html=1;fontSize=12;fontStyle=1;fillColor=#dbeafe;strokeColor=#1d4ed8;strokeWidth=1.5;" value="Consultar Histórico Individual do Aluno&#xa;[RF10, MVP]" vertex="1">
          <mxGeometry height="70" width="270" x="920" y="340" as="geometry" />
        </mxCell>
        <mxCell id="uc-medidas" parent="1" style="ellipse;whiteSpace=wrap;html=1;fontSize=12;fontStyle=1;fillColor=#dbeafe;strokeColor=#1d4ed8;strokeWidth=1.5;" value="Aplicar e Acompanhar Medidas&#xa;[RF07, MVP]" vertex="1">
          <mxGeometry height="65" width="270" x="920" y="510" as="geometry" />
        </mxCell>
        <mxCell id="uc-testemunhas" parent="1" style="ellipse;whiteSpace=wrap;html=1;fontSize=12;fillColor=#ffffff;strokeColor=#334155;" value="Associar Testemunhas / Intervenientes&#xa;[RF06]" vertex="1">
          <mxGeometry height="65" width="270" x="920" y="630" as="geometry" />
        </mxCell>
        <mxCell id="assoc-dir-auth" edge="1" parent="1" source="actor-direcao" style="endArrow=classic;html=1;strokeColor=#1e293b;endFill=1;" target="uc-auth">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="assoc-dir-users" edge="1" parent="1" source="actor-direcao" style="endArrow=classic;html=1;strokeColor=#1e293b;endFill=1;" target="uc-users">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="assoc-dir-acad" edge="1" parent="1" source="actor-direcao" style="endArrow=classic;html=1;strokeColor=#1e293b;endFill=1;" target="uc-acad">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="assoc-dir-rel" edge="1" parent="1" source="actor-direcao" style="endArrow=classic;html=1;strokeColor=#1e293b;endFill=1;" target="uc-relatorios">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="assoc-coord-auth" edge="1" parent="1" source="actor-coordenador" style="endArrow=classic;html=1;strokeColor=#1d4ed8;endFill=1;" target="uc-auth">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="assoc-coord-alunos" edge="1" parent="1" source="actor-coordenador" style="endArrow=classic;html=1;strokeColor=#1d4ed8;endFill=1;" target="uc-alunos">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="assoc-coord-ocor" edge="1" parent="1" source="actor-coordenador" style="endArrow=classic;html=1;strokeColor=#1d4ed8;endFill=1;" target="uc-ocorrencias">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="assoc-coord-hist" edge="1" parent="1" source="actor-coordenador" style="endArrow=classic;html=1;strokeColor=#1d4ed8;endFill=1;" target="uc-historico">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="assoc-coord-enc" edge="1" parent="1" source="actor-coordenador" style="endArrow=classic;html=1;strokeColor=#1d4ed8;endFill=1;" target="uc-encarregados">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="assoc-coord-lemb" edge="1" parent="1" source="actor-coordenador" style="endArrow=classic;html=1;strokeColor=#1d4ed8;endFill=1;" target="uc-lembretes">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="assoc-coord-rel" edge="1" parent="1" source="actor-coordenador" style="endArrow=classic;html=1;strokeColor=#1d4ed8;endFill=1;" target="uc-relatorios">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="assoc-prof-auth" edge="1" parent="1" source="actor-professor" style="endArrow=classic;html=1;strokeColor=#330066;endFill=1;entryX=1;entryY=0.5;entryDx=0;entryDy=0;" target="uc-auth">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="assoc-prof-hist" edge="1" parent="1" source="actor-professor" style="endArrow=classic;html=1;strokeColor=#330066;endFill=1;" target="uc-historico">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="rel-ext-medidas" edge="1" parent="1" source="uc-medidas" style="endArrow=open;endSize=10;dashed=1;html=1;rounded=0;fontSize=11;strokeColor=#1D4ED8;" target="uc-ocorrencias" value="">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="rel-ext-test" edge="1" parent="1" source="uc-testemunhas" style="endArrow=open;endSize=10;dashed=1;html=1;rounded=0;fontSize=11;strokeColor=#1D4ED8;" target="uc-ocorrencias" value="">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
      </root>
    </mxGraphModel>
  </diagram>
</mxfile>
